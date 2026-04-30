from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.customer import Customer
from app.models.dispatch import Dispatch
from app.models.finished_goods_lot import FinishedGoodsLot
from app.schemas.dispatch import DispatchCreate, DispatchRead


router = APIRouter()


@router.get("", response_model=list[DispatchRead])
def list_dispatches(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[DispatchRead]:
    dispatches = (
        db.query(Dispatch)
        .options(joinedload(Dispatch.customer), joinedload(Dispatch.finished_goods_lot))
        .order_by(Dispatch.dispatch_date.desc(), Dispatch.id.desc())
        .all()
    )
    return [
        DispatchRead(
            id=item.id,
            quantity_shipped=item.quantity_shipped,
            dispatch_date=item.dispatch_date,
            invoice_number=item.invoice_number,
            transporter_details=item.transporter_details,
            customer_name=item.customer.name,
            customer_type=item.customer.customer_type,
            finished_goods_lot_id=item.finished_goods_lot_id,
            finished_goods_lot_code=item.finished_goods_lot.lot_id,
        )
        for item in dispatches
    ]


@router.post("", response_model=DispatchRead, status_code=status.HTTP_201_CREATED)
def create_dispatch(
    payload: DispatchCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> DispatchRead:
    finished_goods_lot = db.get(FinishedGoodsLot, payload.finished_goods_lot_id)
    customer = db.get(Customer, payload.customer_id)
    if finished_goods_lot is None:
        raise HTTPException(status_code=404, detail="Finished goods lot not found")
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    if float(finished_goods_lot.quantity_available) < payload.quantity_shipped:
        raise HTTPException(
            status_code=400, detail="Dispatch quantity exceeds available lot balance"
        )

    dispatch = Dispatch(**payload.model_dump())
    db.add(dispatch)
    finished_goods_lot.quantity_available = (
        float(finished_goods_lot.quantity_available) - payload.quantity_shipped
    )
    db.commit()
    db.refresh(dispatch)
    return DispatchRead(
        id=dispatch.id,
        quantity_shipped=dispatch.quantity_shipped,
        dispatch_date=dispatch.dispatch_date,
        invoice_number=dispatch.invoice_number,
        transporter_details=dispatch.transporter_details,
        customer_name=customer.name,
        customer_type=customer.customer_type,
        finished_goods_lot_id=finished_goods_lot.id,
        finished_goods_lot_code=finished_goods_lot.lot_id,
    )
