from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class ProductionBatch(Base):
    __tablename__ = "production_batches"

    id: Mapped[int] = mapped_column(primary_key=True)
    batch_name: Mapped[str] = mapped_column(String(255))
    production_date: Mapped[date] = mapped_column(Date(), index=True)
    operator_name: Mapped[str] = mapped_column(String(255))
    product_name: Mapped[str] = mapped_column(String(255), index=True)
    quantity_produced: Mapped[float] = mapped_column(Numeric(12, 2))
    unit: Mapped[str] = mapped_column(String(32), default="kg")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    materials = relationship(
        "ProductionBatchMaterial",
        back_populates="production_batch",
        cascade="all, delete-orphan",
    )
    finished_goods_lot = relationship(
        "FinishedGoodsLot",
        back_populates="production_batch",
        uselist=False,
        cascade="all, delete-orphan",
    )


class ProductionBatchMaterial(Base):
    __tablename__ = "production_batch_materials"
    __table_args__ = (
        UniqueConstraint(
            "production_batch_id", "raw_material_lot_id", name="uq_batch_material"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    production_batch_id: Mapped[int] = mapped_column(
        ForeignKey("production_batches.id"),
        nullable=False,
        index=True,
    )
    raw_material_lot_id: Mapped[int] = mapped_column(
        ForeignKey("raw_material_lots.id"),
        nullable=False,
        index=True,
    )
    quantity_used: Mapped[float] = mapped_column(Numeric(12, 2))

    production_batch = relationship("ProductionBatch", back_populates="materials")
    raw_material_lot = relationship("RawMaterialLot", back_populates="production_links")
