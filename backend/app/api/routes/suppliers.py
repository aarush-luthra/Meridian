from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.supplier import Supplier
from app.schemas.supplier import SupplierCreate, SupplierRead, SupplierUpdate


router = APIRouter()


@router.get("", response_model=list[SupplierRead])
def list_suppliers(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[Supplier]:
    return db.query(Supplier).order_by(Supplier.name.asc()).all()


@router.post("", response_model=SupplierRead, status_code=status.HTTP_201_CREATED)
def create_supplier(
    payload: SupplierCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> Supplier:
    supplier = Supplier(**payload.model_dump())
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    return supplier


@router.put("/{supplier_id}", response_model=SupplierRead)
def update_supplier(
    supplier_id: int,
    payload: SupplierUpdate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> Supplier:
    supplier = db.get(Supplier, supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    for field, value in payload.model_dump().items():
        setattr(supplier, field, value)
    db.commit()
    db.refresh(supplier)
    return supplier

@router.get("/{supplier_id}/risk-evaluation")
def evaluate_risk(
    supplier_id: int,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
):
    supplier = db.get(Supplier, supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
        
    from sqlalchemy import func
    from app.models.raw_material_lot import RawMaterialLot
    from app.models.qc_result import QCResult
    
    total_orders = db.query(func.count(RawMaterialLot.id)).filter(RawMaterialLot.supplier_id == supplier_id).scalar() or 0
    total_volume = float(db.query(func.sum(RawMaterialLot.quantity_received)).filter(RawMaterialLot.supplier_id == supplier_id).scalar() or 0)
    
    defect_count = db.query(func.count(QCResult.id)).join(RawMaterialLot).filter(
        RawMaterialLot.supplier_id == supplier_id,
        QCResult.status == 'Rejected'
    ).scalar() or 0

    # Approximate other features for ML model if exact fields don't exist yet
    avg_defect_score = (defect_count / total_orders * 10) if total_orders > 0 else 0
    
    features = {
        "total_orders": total_orders,          
        "avg_delay_days": 1.5, # Default pending delay tracking implementation      
        "delay_rate": 0.2,     # Default pending delay tracking implementation     
        "avg_defect_score": avg_defect_score,     
        "total_volume": total_volume         
    }
    
    # Example logic if we queried the DB:
    # stats = db.query(func.count(Order.id), ...).filter(Order.supplier_id == supplier_id).first()
    
    from app.services.ml import evaluate_supplier_risk
    result = evaluate_supplier_risk(
        total_orders=features["total_orders"],
        avg_delay_days=features["avg_delay_days"],
        delay_rate=features["delay_rate"],
        avg_defect_score=features["avg_defect_score"],
        total_volume=features["total_volume"]
    )
    
    return result
