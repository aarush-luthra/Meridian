from collections import defaultdict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, selectinload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.dispatch import Dispatch
from app.models.production_batch import ProductionBatch
from app.models.raw_material_lot import RawMaterialLot
from app.models.supplier import Supplier
from app.schemas.analytics import AnalyticsDashboard
from app.services.inventory import inventory_overview


router = APIRouter(prefix="/analytics")


@router.get("/dashboard", response_model=AnalyticsDashboard)
def analytics_dashboard(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> AnalyticsDashboard:
    inventory = inventory_overview(db)

    # Optimization: Use selectinload instead of joinedload for collections (1-to-many).
    # joinedload on multiple collections causes a massive Cartesian product (row explosion)
    # which severely degrades performance. selectinload issues separate SELECT queries
    # with IN clauses, avoiding the Cartesian product and improving load times.
    suppliers = (
        db.query(Supplier)
        .options(
            selectinload(Supplier.raw_material_lots).selectinload(
                RawMaterialLot.qc_results
            )
        )
        .all()
    )
    supplier_quality_scores = []
    for supplier in suppliers:
        qc_results = [
            result for lot in supplier.raw_material_lots for result in lot.qc_results
        ]
        passed = sum(
            1 for result in qc_results if result.status in {"pass", "released"}
        )
        total = len(qc_results)
        supplier_quality_scores.append(
            {
                "supplier_name": supplier.name,
                "score_percent": round((passed / total) * 100, 2) if total else None,
                "qc_samples": total,
            }
        )

    # Optimization: Use selectinload for 1-to-many relationship instead of joinedload
    # to avoid Cartesian product and reduce database load and memory usage.
    batches = (
        db.query(ProductionBatch).options(selectinload(ProductionBatch.materials)).all()
    )
    batch_yield_analysis = []
    for batch in batches:
        input_quantity = sum(float(item.quantity_used) for item in batch.materials)
        output_quantity = float(batch.quantity_produced)
        batch_yield_analysis.append(
            {
                "batch_name": batch.batch_name,
                "product_name": batch.product_name,
                "input_quantity": input_quantity,
                "output_quantity": output_quantity,
                "yield_percent": round((output_quantity / input_quantity) * 100, 2)
                if input_quantity
                else None,
            }
        )

    trends = defaultdict(float)
    dispatches = db.query(Dispatch).all()
    for dispatch in dispatches:
        key = dispatch.dispatch_date.strftime("%Y-%m")
        trends[key] += float(dispatch.quantity_shipped)
    dispatch_trends = [
        {"month": month, "quantity_shipped": quantity}
        for month, quantity in sorted(trends.items())
    ]

    return AnalyticsDashboard(
        expiring_lots=inventory["expiry_alerts"],
        supplier_quality_scores=supplier_quality_scores,
        batch_yield_analysis=batch_yield_analysis,
        dispatch_trends=dispatch_trends,
    )
