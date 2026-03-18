from datetime import date

from pydantic import BaseModel, ConfigDict

from app.schemas.raw_material_lot import RawMaterialLotRead


class ProductionBatchMaterialItem(BaseModel):
    raw_material_lot_id: int
    quantity_used: float


class ProductionBatchCreate(BaseModel):
    batch_name: str
    production_date: date
    operator_name: str
    product_name: str
    quantity_produced: float
    unit: str
    materials: list[ProductionBatchMaterialItem]


class ProductionBatchMaterialRead(BaseModel):
    raw_material_lot_id: int
    quantity_used: float
    raw_material_lot: RawMaterialLotRead

    model_config = ConfigDict(from_attributes=True)


class FinishedGoodsLotRead(BaseModel):
    id: int
    lot_id: str
    packaged_on: date
    quantity_available: float
    unit: str

    model_config = ConfigDict(from_attributes=True)


class ProductionBatchRead(BaseModel):
    id: int
    batch_name: str
    production_date: date
    operator_name: str
    product_name: str
    quantity_produced: float
    unit: str
    materials: list[ProductionBatchMaterialRead]
    finished_goods_lot: FinishedGoodsLotRead | None = None

    model_config = ConfigDict(from_attributes=True)
