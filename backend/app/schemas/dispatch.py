from datetime import date

from pydantic import BaseModel, ConfigDict


class DispatchCreate(BaseModel):
    finished_goods_lot_id: int
    customer_id: int
    quantity_shipped: float
    dispatch_date: date
    invoice_number: str
    transporter_details: str


class DispatchRead(BaseModel):
    id: int
    quantity_shipped: float
    dispatch_date: date
    invoice_number: str
    transporter_details: str
    customer_name: str
    customer_type: str
    finished_goods_lot_id: int
    finished_goods_lot_code: str

    model_config = ConfigDict(from_attributes=True)
