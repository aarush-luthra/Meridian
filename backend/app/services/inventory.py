from datetime import date, timedelta

from sqlalchemy.orm import Session, selectinload

from app.core.config import settings
from app.models.dispatch import Dispatch
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.production_batch import ProductionBatchMaterial
from app.models.qc_result import QCResult
from app.models.raw_material_lot import RawMaterialLot
from app.models.waste_event import WasteEvent


def latest_qc_status(raw_material_lot: RawMaterialLot) -> str:
    if not raw_material_lot.qc_results:
        return "pending"
    latest = sorted(raw_material_lot.qc_results, key=lambda item: (item.test_date, item.id), reverse=True)[0]
    if latest.status == "hold" and latest.is_released:
        return "released"
    return latest.status


def raw_material_balance(raw_material_lot: RawMaterialLot) -> float:
    consumed = sum(float(item.quantity_used) for item in raw_material_lot.production_links)
    wasted = sum(float(item.quantity) for item in raw_material_lot.waste_events)
    return float(raw_material_lot.quantity_received) - consumed - wasted


def finished_goods_balance(finished_goods_lot: FinishedGoodsLot) -> float:
    return float(finished_goods_lot.quantity_available)


def inventory_overview(db: Session) -> dict:
    # Eagerly load all relationships required to calculate balances and statuses
    # This prevents an N+1 query problem when processing lots
    # Used `selectinload` over `joinedload` to avoid Cartesian product issues when loading multiple 1-to-many collections.
    # Expected impact: reduces ~5 queries per lot down to 4 constant queries total regardless of item count.
    raw_lots = db.query(RawMaterialLot).options(
        selectinload(RawMaterialLot.qc_results),
        selectinload(RawMaterialLot.production_links),
        selectinload(RawMaterialLot.waste_events)
    ).all()

    fg_lots = db.query(FinishedGoodsLot).options(
        selectinload(FinishedGoodsLot.production_batch),
        selectinload(FinishedGoodsLot.dispatches)
    ).all()

    today = date.today()
    alert_cutoff = today + timedelta(days=settings.expiry_alert_days)

    raw_materials = [
        {
            "id": lot.id,
            "lot_id": lot.lot_id,
            "ingredient_name": lot.ingredient_name,
            "best_before_date": lot.best_before_date,
            "storage_location": lot.storage_location,
            "remaining_quantity": raw_material_balance(lot),
            "unit": lot.unit,
            "qc_status": latest_qc_status(lot),
        }
        for lot in raw_lots
    ]

    finished_goods = [
        {
            "id": lot.id,
            "lot_id": lot.lot_id,
            "product_name": lot.production_batch.product_name if lot.production_batch else "Unknown",
            "packaged_on": lot.packaged_on,
            "available_quantity": finished_goods_balance(lot),
            "unit": lot.unit,
            "dispatch_count": len(lot.dispatches),
        }
        for lot in fg_lots
    ]

    fefo_recommendations = [
        item
        for item in sorted(raw_materials, key=lambda lot: lot["best_before_date"])
        if item["remaining_quantity"] > 0 and item["qc_status"] in {"pass", "released", "pending"}
    ]

    expiry_alerts = [
        item
        for item in raw_materials
        if item["remaining_quantity"] > 0 and today <= item["best_before_date"] <= alert_cutoff
    ]

    return {
        "raw_materials": raw_materials,
        "finished_goods": finished_goods,
        "fefo_recommendations": fefo_recommendations,
        "expiry_alerts": expiry_alerts,
    }
