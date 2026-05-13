from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload, selectinload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.dispatch import Dispatch
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.production_batch import ProductionBatch, ProductionBatchMaterial
from app.models.raw_material_lot import RawMaterialLot
from app.schemas.traceability import (
    BackwardTraceResponse,
    CustomerDispatchNode,
    FinishedGoodsNode,
    ForwardTraceLink,
    ForwardTraceResponse,
    ProductionBatchNode,
    ProductionBatchWithMaterials,
    RawMaterialWithSupplier,
)


router = APIRouter()


@router.get("/forward/raw-material/{lot_id}", response_model=ForwardTraceResponse)
def forward_trace_raw_material(
    lot_id: str,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> ForwardTraceResponse:
    raw_material_lot = (
        db.query(RawMaterialLot)
        .options(
            joinedload(RawMaterialLot.supplier),
            # BOLT OPTIMIZATION: Use selectinload instead of joinedload for 1-to-many collections
            # This prevents Cartesian product row explosion when querying deep graphs,
            # drastically improving memory usage and reducing response latency for complex traces.
            selectinload(RawMaterialLot.production_links)
            .joinedload(ProductionBatchMaterial.production_batch)
            .joinedload(ProductionBatch.finished_goods_lot)
            .selectinload(FinishedGoodsLot.dispatches)
            .joinedload(Dispatch.customer),
        )
        .filter(RawMaterialLot.lot_id == lot_id)
        .first()
    )
    if raw_material_lot is None:
        raise HTTPException(status_code=404, detail="Raw material lot not found")
    return ForwardTraceResponse(
        lot_id=raw_material_lot.lot_id,
        ingredient_name=raw_material_lot.ingredient_name,
        supplier=raw_material_lot.supplier,
        downstream_batches=[
            ForwardTraceLink(
                production_batch=ProductionBatchNode.model_validate(
                    link.production_batch
                ),
                finished_goods_lot=FinishedGoodsNode.model_validate(
                    link.production_batch.finished_goods_lot
                )
                if link.production_batch.finished_goods_lot
                else None,
                customer_dispatches=[
                    CustomerDispatchNode(
                        customer_name=dispatch.customer.name,
                        customer_type=dispatch.customer.customer_type,
                        quantity_shipped=dispatch.quantity_shipped,
                        dispatch_date=dispatch.dispatch_date,
                        invoice_number=dispatch.invoice_number,
                    )
                    for dispatch in (
                        link.production_batch.finished_goods_lot.dispatches
                        if link.production_batch.finished_goods_lot
                        else []
                    )
                ],
            )
            for link in raw_material_lot.production_links
        ],
    )


@router.get("/backward/finished-goods/{lot_id}", response_model=BackwardTraceResponse)
def backward_trace_finished_goods(
    lot_id: str,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> BackwardTraceResponse:
    finished_goods = (
        db.query(FinishedGoodsLot)
        .options(
            joinedload(FinishedGoodsLot.production_batch)
            # BOLT OPTIMIZATION: Use selectinload instead of joinedload for 1-to-many collections
            # This prevents Cartesian product row explosion when querying deep graphs,
            # drastically improving memory usage and reducing response latency for complex traces.
            .selectinload(ProductionBatch.materials)
            .joinedload(ProductionBatchMaterial.raw_material_lot)
            .joinedload(RawMaterialLot.supplier),
        )
        .filter(FinishedGoodsLot.lot_id == lot_id)
        .first()
    )
    if finished_goods is None:
        raise HTTPException(status_code=404, detail="Finished goods lot not found")
    return BackwardTraceResponse(
        lot_id=finished_goods.lot_id,
        packaged_on=finished_goods.packaged_on,
        quantity_available=finished_goods.quantity_available,
        unit=finished_goods.unit,
        production_batch=ProductionBatchWithMaterials(
            id=finished_goods.production_batch.id,
            batch_name=finished_goods.production_batch.batch_name,
            product_name=finished_goods.production_batch.product_name,
            production_date=finished_goods.production_batch.production_date,
            operator_name=finished_goods.production_batch.operator_name,
            quantity_produced=finished_goods.production_batch.quantity_produced,
            unit=finished_goods.production_batch.unit,
            raw_material_lots=[
                RawMaterialWithSupplier(
                    lot_id=material.raw_material_lot.lot_id,
                    ingredient_name=material.raw_material_lot.ingredient_name,
                    supplier_batch_number=material.raw_material_lot.supplier_batch_number,
                    quantity_received=material.raw_material_lot.quantity_received,
                    unit=material.raw_material_lot.unit,
                    supplier=material.raw_material_lot.supplier,
                )
                for material in finished_goods.production_batch.materials
            ],
        ),
    )
