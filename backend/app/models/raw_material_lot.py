from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class RawMaterialLot(Base):
    __tablename__ = "raw_material_lots"

    id: Mapped[int] = mapped_column(primary_key=True)
    lot_id: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.id"), nullable=False, index=True
    )
    ingredient_name: Mapped[str] = mapped_column(String(120), index=True)
    supplier_batch_number: Mapped[str] = mapped_column(String(120))
    quantity_received: Mapped[float] = mapped_column(Numeric(12, 2))
    unit: Mapped[str] = mapped_column(String(32))
    best_before_date: Mapped[date] = mapped_column(Date())
    storage_location: Mapped[str] = mapped_column(String(120))
    received_at: Mapped[date] = mapped_column(Date(), default=date.today)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    supplier = relationship("Supplier", back_populates="raw_material_lots")
    production_links = relationship(
        "ProductionBatchMaterial", back_populates="raw_material_lot"
    )
    qc_results = relationship(
        "QCResult", back_populates="raw_material_lot", cascade="all, delete-orphan"
    )
    documents = relationship(
        "LotDocument", back_populates="raw_material_lot", cascade="all, delete-orphan"
    )
    waste_events = relationship("WasteEvent", back_populates="raw_material_lot")
