from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class QCResultCreate(BaseModel):
    raw_material_lot_id: int
    tested_by: str
    test_date: date
    status: str
    parameters_checked: str
    remarks: str | None = None
    hold_reason: str | None = None


class QCResultRead(BaseModel):
    id: int
    raw_material_lot_id: int
    raw_material_lot_code: str
    ingredient_name: str
    tested_by: str
    test_date: date
    status: str
    parameters_checked: str
    remarks: str | None = None
    hold_reason: str | None = None
    is_released: bool
    released_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class DocumentRead(BaseModel):
    id: int
    raw_material_lot_id: int
    raw_material_lot_code: str
    document_type: str
    file_name: str
    file_path: str
    uploaded_at: datetime

    model_config = ConfigDict(from_attributes=True)
