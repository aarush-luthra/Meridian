from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.raw_material_lot import RawMaterialLot
from app.models.waste_event import WasteEvent
from app.schemas.inventory import InventoryOverview, WasteEventCreate, WasteEventRead
from app.services.inventory import inventory_overview


router = APIRouter(prefix="/inventory")


@router.get("/overview", response_model=InventoryOverview)
def get_inventory_overview(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> InventoryOverview:
    overview = inventory_overview(db)
    waste_events = (
        db.query(WasteEvent)
        .options(
            joinedload(WasteEvent.raw_material_lot),
            joinedload(WasteEvent.finished_goods_lot),
        )
        .order_by(WasteEvent.event_date.desc(), WasteEvent.id.desc())
        .all()
    )
    overview["waste_events"] = [
        WasteEventRead(
            id=item.id,
            material_reference=item.raw_material_lot.lot_id
            if item.raw_material_lot
            else item.finished_goods_lot.lot_id,
            quantity=item.quantity,
            unit=item.unit,
            reason=item.reason,
            event_date=item.event_date,
        )
        for item in waste_events
    ]
    return InventoryOverview(**overview)


@router.post(
    "/waste", response_model=WasteEventRead, status_code=status.HTTP_201_CREATED
)
def create_waste_event(
    payload: WasteEventCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> WasteEventRead:
    if not payload.raw_material_lot_id and not payload.finished_goods_lot_id:
        raise HTTPException(
            status_code=400,
            detail="Waste must reference a raw material or finished goods lot",
        )
    raw_lot = (
        db.get(RawMaterialLot, payload.raw_material_lot_id)
        if payload.raw_material_lot_id
        else None
    )
    fg_lot = (
        db.get(FinishedGoodsLot, payload.finished_goods_lot_id)
        if payload.finished_goods_lot_id
        else None
    )
    if payload.raw_material_lot_id and raw_lot is None:
        raise HTTPException(status_code=404, detail="Raw material lot not found")
    if payload.finished_goods_lot_id and fg_lot is None:
        raise HTTPException(status_code=404, detail="Finished goods lot not found")
    if fg_lot and float(fg_lot.quantity_available) < payload.quantity:
        raise HTTPException(
            status_code=400,
            detail="Waste quantity exceeds available finished goods balance",
        )

    waste_event = WasteEvent(**payload.model_dump())
    db.add(waste_event)
    if fg_lot:
        fg_lot.quantity_available = float(fg_lot.quantity_available) - payload.quantity
    db.commit()
    db.refresh(waste_event)
    return WasteEventRead(
        id=waste_event.id,
        material_reference=raw_lot.lot_id if raw_lot else fg_lot.lot_id,
        quantity=waste_event.quantity,
        unit=waste_event.unit,
        reason=waste_event.reason,
        event_date=waste_event.event_date,
    )
