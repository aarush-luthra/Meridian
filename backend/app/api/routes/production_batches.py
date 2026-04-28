from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload, selectinload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.production_batch import ProductionBatch, ProductionBatchMaterial
from app.models.raw_material_lot import RawMaterialLot
from app.schemas.production_batch import (
    FinishedGoodsLotRead,
    ProductionBatchCreate,
    ProductionBatchRead,
    ProductionBatchMaterialRead,
)
from app.services.lot_ids import generate_lot_id


router = APIRouter()


def _serialize_batch(batch: ProductionBatch) -> ProductionBatchRead:
    return ProductionBatchRead(
        id=batch.id,
        batch_name=batch.batch_name,
        production_date=batch.production_date,
        operator_name=batch.operator_name,
        product_name=batch.product_name,
        quantity_produced=batch.quantity_produced,
        unit=batch.unit,
        materials=[
            ProductionBatchMaterialRead(
                raw_material_lot_id=material.raw_material_lot_id,
                quantity_used=material.quantity_used,
                raw_material_lot=material.raw_material_lot,
            )
            for material in batch.materials
        ],
        finished_goods_lot=FinishedGoodsLotRead.model_validate(batch.finished_goods_lot)
        if batch.finished_goods_lot
        else None,
    )


@router.get("", response_model=list[ProductionBatchRead])
def list_production_batches(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[ProductionBatchRead]:
    batches = (
        db.query(ProductionBatch)
        .options(
            # Optimization: Use selectinload instead of joinedload for the one-to-many collection
            # to prevent Cartesian product (row explosion) performance issues.
            selectinload(ProductionBatch.materials).joinedload(
                ProductionBatchMaterial.raw_material_lot
            ),
            joinedload(ProductionBatch.finished_goods_lot),
        )
        .order_by(ProductionBatch.production_date.desc(), ProductionBatch.id.desc())
        .all()
    )
    return [_serialize_batch(batch) for batch in batches]


@router.post(
    "", response_model=ProductionBatchRead, status_code=status.HTTP_201_CREATED
)
def create_production_batch(
    payload: ProductionBatchCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> ProductionBatchRead:
    raw_material_ids = [item.raw_material_lot_id for item in payload.materials]
    lots = (
        db.query(RawMaterialLot).filter(RawMaterialLot.id.in_(raw_material_ids)).all()
    )
    if len(lots) != len(set(raw_material_ids)):
        raise HTTPException(
            status_code=404, detail="One or more raw material lots were not found"
        )

    batch = ProductionBatch(
        batch_name=payload.batch_name,
        production_date=payload.production_date,
        operator_name=payload.operator_name,
        product_name=payload.product_name,
        quantity_produced=payload.quantity_produced,
        unit=payload.unit,
    )
    db.add(batch)
    db.flush()

    for material in payload.materials:
        db.add(
            ProductionBatchMaterial(
                production_batch_id=batch.id,
                raw_material_lot_id=material.raw_material_lot_id,
                quantity_used=material.quantity_used,
            )
        )

    finished_goods_lot = FinishedGoodsLot(
        lot_id=generate_lot_id(db, FinishedGoodsLot, "FG", payload.production_date),
        production_batch_id=batch.id,
        packaged_on=payload.production_date,
        quantity_available=payload.quantity_produced,
        unit=payload.unit,
    )
    db.add(finished_goods_lot)

    db.commit()

    batch = (
        db.query(ProductionBatch)
        .options(
            # Optimization: Use selectinload instead of joinedload for the one-to-many collection
            # to prevent Cartesian product (row explosion) performance issues.
            selectinload(ProductionBatch.materials).joinedload(
                ProductionBatchMaterial.raw_material_lot
            ),
            joinedload(ProductionBatch.finished_goods_lot),
        )
        .filter(ProductionBatch.id == batch.id)
        .first()
    )
    return _serialize_batch(batch)
