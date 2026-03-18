from datetime import date

from pydantic import BaseModel


class WasteEventCreate(BaseModel):
    raw_material_lot_id: int | None = None
    finished_goods_lot_id: int | None = None
    quantity: float
    unit: str
    reason: str
    event_date: date


class WasteEventRead(BaseModel):
    id: int
    material_reference: str
    quantity: float
    unit: str
    reason: str
    event_date: date


class InventoryOverview(BaseModel):
    raw_materials: list[dict]
    finished_goods: list[dict]
    fefo_recommendations: list[dict]
    expiry_alerts: list[dict]
    waste_events: list[WasteEventRead]
