from datetime import date

from pydantic import BaseModel, ConfigDict

from app.schemas.supplier import SupplierRead


class ProductionBatchNode(BaseModel):
    id: int
    batch_name: str
    product_name: str
    production_date: date

    model_config = ConfigDict(from_attributes=True)


class FinishedGoodsNode(BaseModel):
    id: int
    lot_id: str
    packaged_on: date
    quantity_available: float
    unit: str

    model_config = ConfigDict(from_attributes=True)


class CustomerDispatchNode(BaseModel):
    customer_name: str
    customer_type: str
    quantity_shipped: float
    dispatch_date: date
    invoice_number: str


class ForwardTraceLink(BaseModel):
    production_batch: ProductionBatchNode
    finished_goods_lot: FinishedGoodsNode | None = None
    customer_dispatches: list[CustomerDispatchNode] = []


class ForwardTraceResponse(BaseModel):
    lot_id: str
    ingredient_name: str
    supplier: SupplierRead
    downstream_batches: list[ForwardTraceLink]


class RawMaterialWithSupplier(BaseModel):
    lot_id: str
    ingredient_name: str
    supplier_batch_number: str
    quantity_received: float
    unit: str
    supplier: SupplierRead

    model_config = ConfigDict(from_attributes=True)


class ProductionBatchWithMaterials(BaseModel):
    id: int
    batch_name: str
    product_name: str
    production_date: date
    operator_name: str
    quantity_produced: float
    unit: str
    raw_material_lots: list[RawMaterialWithSupplier]


class BackwardTraceResponse(BaseModel):
    lot_id: str
    packaged_on: date
    quantity_available: float
    unit: str
    production_batch: ProductionBatchWithMaterials

    model_config = ConfigDict(from_attributes=True)
