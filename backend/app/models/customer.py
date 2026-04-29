from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    customer_type: Mapped[str] = mapped_column(String(64), index=True)
    contact_information: Mapped[str] = mapped_column(String(255))
    address: Mapped[str] = mapped_column(Text())
    gstin: Mapped[str | None] = mapped_column(String(32), nullable=True)
    linked_supplier_id: Mapped[int | None] = mapped_column(
        ForeignKey("suppliers.id"), nullable=True
    )

    linked_supplier = relationship("Supplier", back_populates="customers")
    dispatches = relationship("Dispatch", back_populates="customer")
