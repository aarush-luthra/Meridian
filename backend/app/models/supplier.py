from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    contact_information: Mapped[str] = mapped_column(String(255))
    fssai_license_number: Mapped[str] = mapped_column(String(100), unique=True)
    address: Mapped[str] = mapped_column(Text())
    ingredient_types_supplied: Mapped[str] = mapped_column(Text())

    raw_material_lots = relationship("RawMaterialLot", back_populates="supplier")
    customers = relationship("Customer", back_populates="linked_supplier")
