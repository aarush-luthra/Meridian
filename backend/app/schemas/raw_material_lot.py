from datetime import date

from pydantic import BaseModel, ConfigDict

from app.schemas.supplier import SupplierRead


class RawMaterialLotCreate(BaseModel):
    supplier_id: int
    ingredient_name: str
    supplier_batch_number: str
    quantity_received: float
    unit: str
    best_before_date: date
    storage_location: str
    received_at: date


class RawMaterialLotRead(BaseModel):
    id: int
    lot_id: str
    ingredient_name: str
    supplier_batch_number: str
    quantity_received: float
    unit: str
    best_before_date: date
    storage_location: str
    received_at: date
    supplier: SupplierRead

    model_config = ConfigDict(from_attributes=True)
