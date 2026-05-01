from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.dispatch import Dispatch
from app.models.production_batch import ProductionBatch
from app.models.raw_material_lot import RawMaterialLot
from app.services.export_pdf import build_register_pdf


router = APIRouter(prefix="/exports")


def pdf_response(filename: str, content: bytes) -> Response:
    return Response(
        content=content,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/raw-material-register.pdf")
def raw_material_register(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> Response:
    lots = db.query(RawMaterialLot).options(joinedload(RawMaterialLot.supplier)).all()
    pdf = build_register_pdf(
        "Raw Material Register",
        ["Lot ID", "Ingredient", "Supplier", "Qty", "Unit", "Best Before", "Storage"],
        [
            [
                lot.lot_id,
                lot.ingredient_name,
                lot.supplier.name,
                str(lot.quantity_received),
                lot.unit,
                lot.best_before_date.isoformat(),
                lot.storage_location,
            ]
            for lot in lots
        ],
    )
    return pdf_response("raw-material-register.pdf", pdf)


@router.get("/production-register.pdf")
def production_register(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> Response:
    batches = (
        db.query(ProductionBatch)
        .options(joinedload(ProductionBatch.finished_goods_lot))
        .all()
    )
    pdf = build_register_pdf(
        "Production Register",
        ["Batch", "Date", "Operator", "Product", "Qty", "Unit", "FG Lot"],
        [
            [
                batch.batch_name,
                batch.production_date.isoformat(),
                batch.operator_name,
                batch.product_name,
                str(batch.quantity_produced),
                batch.unit,
                batch.finished_goods_lot.lot_id if batch.finished_goods_lot else "",
            ]
            for batch in batches
        ],
    )
    return pdf_response("production-register.pdf", pdf)


@router.get("/distribution-register.pdf")
def distribution_register(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> Response:
    dispatches = (
        db.query(Dispatch)
        .options(joinedload(Dispatch.customer), joinedload(Dispatch.finished_goods_lot))
        .all()
    )
    pdf = build_register_pdf(
        "Distribution Register",
        ["Dispatch Date", "FG Lot", "Customer", "Qty", "Invoice", "Transporter"],
        [
            [
                dispatch.dispatch_date.isoformat(),
                dispatch.finished_goods_lot.lot_id,
                dispatch.customer.name,
                str(dispatch.quantity_shipped),
                dispatch.invoice_number,
                dispatch.transporter_details,
            ]
            for dispatch in dispatches
        ],
    )
    return pdf_response("distribution-register.pdf", pdf)
