from datetime import date

from pydantic import BaseModel, ConfigDict


class ProductionBatchSummary(BaseModel):
    id: int
    batch_name: str
    product_name: str
    production_date: date

    model_config = ConfigDict(from_attributes=True)


class FinishedGoodsLotDetail(BaseModel):
    id: int
    lot_id: str
    packaged_on: date
    quantity_available: float
    unit: str
    production_batch: ProductionBatchSummary
    dispatch_count: int = 0

    model_config = ConfigDict(from_attributes=True)
