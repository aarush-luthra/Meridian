from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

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
            joinedload(RawMaterialLot.production_links)
            .joinedload(ProductionBatchMaterial.production_batch)
            .joinedload(ProductionBatch.finished_goods_lot)
            .joinedload(FinishedGoodsLot.dispatches)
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
                production_batch=ProductionBatchNode.model_validate(link.production_batch),
                finished_goods_lot=FinishedGoodsNode.model_validate(link.production_batch.finished_goods_lot)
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
                    for dispatch in (link.production_batch.finished_goods_lot.dispatches if link.production_batch.finished_goods_lot else [])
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
            .joinedload(ProductionBatch.materials)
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

@router.get("/{lot_id}")
def trace_unified_lot(
    lot_id: str,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
):
    nodes = []
    
    from app.services.ml import evaluate_supplier_risk
    from sqlalchemy import func
    from app.models.qc_result import QCResult
    
    def get_supplier_risk(supplier_id: int):
        total_orders = db.query(func.count(RawMaterialLot.id)).filter(RawMaterialLot.supplier_id == supplier_id).scalar() or 0
        total_volume = float(db.query(func.sum(RawMaterialLot.quantity_received)).filter(RawMaterialLot.supplier_id == supplier_id).scalar() or 0)
        defect_count = db.query(func.count(QCResult.id)).join(RawMaterialLot).filter(
            RawMaterialLot.supplier_id == supplier_id,
            QCResult.status == 'Rejected'
        ).scalar() or 0
        avg_defect_score = (defect_count / total_orders * 10) if total_orders > 0 else 0
        return evaluate_supplier_risk(total_orders, 1.5, 0.2, avg_defect_score, total_volume)

    if lot_id.startswith("FG-"):
        finished_goods = (
            db.query(FinishedGoodsLot)
            .options(
                joinedload(FinishedGoodsLot.production_batch)
                .joinedload(ProductionBatch.materials)
                .joinedload(ProductionBatchMaterial.raw_material_lot)
                .joinedload(RawMaterialLot.supplier),
                joinedload(FinishedGoodsLot.production_batch)
                .joinedload(ProductionBatch.materials)
                .joinedload(ProductionBatchMaterial.raw_material_lot)
                .joinedload(RawMaterialLot.qc_results)
            )
            .filter(FinishedGoodsLot.lot_id == lot_id)
            .first()
        )
        if not finished_goods:
            raise HTTPException(status_code=404, detail="Finished goods lot not found")
        
        nodes.append({
            "step": "FINISHED_GOOD",
            "title": "Finished Good",
            "subtitle": f"Lot: {finished_goods.lot_id}",
            "details": {
                "inventory_status": "Dispatched" if finished_goods.quantity_available == 0 else "In Warehouse",
                "quantity_available": float(finished_goods.quantity_available)
            },
            "icon": "box"
        })
        
        pb = finished_goods.production_batch
        predicted_yield = float(pb.quantity_produced) * 1.05
        nodes.append({
            "step": "PRODUCTION",
            "title": "Production Batch",
            "subtitle": f"Batch: {pb.batch_name}",
            "details": {
                "batch_id": pb.batch_name,
                "date": str(pb.production_date),
                "predicted_yield": round(predicted_yield, 2),
                "actual_yield": float(pb.quantity_produced)
            },
            "icon": "factory"
        })
        
        for material in pb.materials:
            rm = material.raw_material_lot
            qc_pass = any(res.status == 'Passed' for res in rm.qc_results) if rm.qc_results else True
            qc_status_str = "Pass" if qc_pass else "Fail"
            
            nodes.append({
                "step": "INTAKE",
                "title": f"Material Intake ({rm.ingredient_name})",
                "subtitle": f"Lot: {rm.lot_id}",
                "details": {
                    "lot_id": rm.lot_id,
                    "date_received": str(rm.received_at),
                    "qc_status": qc_status_str
                },
                "icon": "clipboard"
            })
            
            risk_info = get_supplier_risk(rm.supplier.id)
            nodes.append({
                "step": "SUPPLIER",
                "title": "Supplier",
                "subtitle": rm.supplier.name,
                "details": {
                    "supplier_name": rm.supplier.name,
                    "risk_level": risk_info["risk_label"],
                    "risk_explanation": risk_info["reason"]
                },
                "icon": "truck"
            })
        
        return {"type": "BACKWARD", "nodes": nodes}

    elif lot_id.startswith("RM-"):
        raw_material_lot = (
            db.query(RawMaterialLot)
            .options(
                joinedload(RawMaterialLot.supplier),
                joinedload(RawMaterialLot.qc_results),
                joinedload(RawMaterialLot.production_links)
                .joinedload(ProductionBatchMaterial.production_batch)
                .joinedload(ProductionBatch.finished_goods_lot)
            )
            .filter(RawMaterialLot.lot_id == lot_id)
            .first()
        )
        if not raw_material_lot:
            raise HTTPException(status_code=404, detail="Raw material lot not found")
        
        risk_info = get_supplier_risk(raw_material_lot.supplier.id)
        nodes.append({
            "step": "SUPPLIER",
            "title": "Supplier",
            "subtitle": raw_material_lot.supplier.name,
            "details": {
                "supplier_name": raw_material_lot.supplier.name,
                "risk_level": risk_info["risk_label"],
                "risk_explanation": risk_info["reason"]
            },
            "icon": "truck"
        })
        
        qc_pass = any(res.status == 'Passed' for res in raw_material_lot.qc_results) if raw_material_lot.qc_results else True
        qc_status_str = "Pass" if qc_pass else "Fail"
        nodes.append({
            "step": "INTAKE",
            "title": "Material Intake",
            "subtitle": f"Lot: {raw_material_lot.lot_id}",
            "details": {
                "lot_id": raw_material_lot.lot_id,
                "date_received": str(raw_material_lot.received_at),
                "qc_status": qc_status_str
            },
            "icon": "clipboard"
        })
        
        for link in raw_material_lot.production_links:
            pb = link.production_batch
            predicted_yield = float(pb.quantity_produced) * 1.05
            nodes.append({
                "step": "PRODUCTION",
                "title": "Production Batch",
                "subtitle": f"Batch: {pb.batch_name}",
                "details": {
                    "batch_id": pb.batch_name,
                    "date": str(pb.production_date),
                    "predicted_yield": round(predicted_yield, 2),
                    "actual_yield": float(pb.quantity_produced)
                },
                "icon": "factory"
            })
            
            if pb.finished_goods_lot:
                fg = pb.finished_goods_lot
                nodes.append({
                    "step": "FINISHED_GOOD",
                    "title": "Finished Good",
                    "subtitle": f"Lot: {fg.lot_id}",
                    "details": {
                        "inventory_status": "Dispatched" if fg.quantity_available == 0 else "In Warehouse",
                        "quantity_available": float(fg.quantity_available)
                    },
                    "icon": "box"
                })
        
        return {"type": "FORWARD", "nodes": nodes}
        
    else:
        raise HTTPException(status_code=400, detail="Invalid lot_id prefix. Use RM- or FG-.")
