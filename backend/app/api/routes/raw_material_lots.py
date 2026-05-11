from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload, selectinload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.raw_material_lot import RawMaterialLot
from app.models.supplier import Supplier
from app.schemas.raw_material_lot import RawMaterialLotCreate, RawMaterialLotRead
from app.services.lot_ids import generate_lot_id


router = APIRouter()


@router.get("", response_model=list[RawMaterialLotRead])
def list_raw_material_lots(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[RawMaterialLot]:
    return (
        db.query(RawMaterialLot)
        # ⚡ Bolt: Use selectinload for 1-to-many relationship (qc_results)
        .options(
            joinedload(RawMaterialLot.supplier), selectinload(RawMaterialLot.qc_results)
        )
        .order_by(RawMaterialLot.received_at.desc(), RawMaterialLot.id.desc())
        .all()
    )


@router.post("", response_model=RawMaterialLotRead, status_code=status.HTTP_201_CREATED)
def create_raw_material_lot(
    payload: RawMaterialLotCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> RawMaterialLot:
    supplier = db.get(Supplier, payload.supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    lot = RawMaterialLot(
        lot_id=generate_lot_id(db, RawMaterialLot, "RM", payload.received_at),
        **payload.model_dump(),
    )
    db.add(lot)
    db.commit()
    db.refresh(lot)
    return lot
