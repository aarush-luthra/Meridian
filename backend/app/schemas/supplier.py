from pydantic import BaseModel, ConfigDict


class SupplierBase(BaseModel):
    name: str
    contact_information: str
    fssai_license_number: str
    address: str
    ingredient_types_supplied: str


class SupplierCreate(SupplierBase):
    pass


class SupplierUpdate(SupplierBase):
    pass


class SupplierRead(SupplierBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
