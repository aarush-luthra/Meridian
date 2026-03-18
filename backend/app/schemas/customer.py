from pydantic import BaseModel, ConfigDict


class CustomerBase(BaseModel):
    name: str
    customer_type: str
    contact_information: str
    address: str
    gstin: str | None = None
    linked_supplier_id: int | None = None


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(CustomerBase):
    pass


class CustomerRead(CustomerBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
