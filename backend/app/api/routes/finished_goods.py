from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload, selectinload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.finished_goods_lot import FinishedGoodsLot
from app.schemas.finished_goods import FinishedGoodsLotDetail


router = APIRouter()


@router.get("", response_model=list[FinishedGoodsLotDetail])
def list_finished_goods_lots(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[FinishedGoodsLotDetail]:
    # ⚡ Bolt: Use selectinload for one-to-many relationships (dispatches) to prevent Cartesian product row explosion.
    lots = (
        db.query(FinishedGoodsLot)
        .options(
            joinedload(FinishedGoodsLot.production_batch),
            selectinload(FinishedGoodsLot.dispatches),
        )
        .order_by(FinishedGoodsLot.packaged_on.desc(), FinishedGoodsLot.id.desc())
        .all()
    )
    return [
        FinishedGoodsLotDetail(
            id=lot.id,
            lot_id=lot.lot_id,
            packaged_on=lot.packaged_on,
            quantity_available=lot.quantity_available,
            unit=lot.unit,
            production_batch=lot.production_batch,
            dispatch_count=len(lot.dispatches),
        )
        for lot in lots
    ]
