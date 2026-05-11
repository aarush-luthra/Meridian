from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class FinishedGoodsLot(Base):
    __tablename__ = "finished_goods_lots"

    id: Mapped[int] = mapped_column(primary_key=True)
    lot_id: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    production_batch_id: Mapped[int] = mapped_column(
        ForeignKey("production_batches.id"),
        nullable=False,
        unique=True,
        index=True,
    )
    packaged_on: Mapped[date] = mapped_column(Date())
    quantity_available: Mapped[float] = mapped_column(Numeric(12, 2))
    unit: Mapped[str] = mapped_column(String(32))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    production_batch = relationship(
        "ProductionBatch", back_populates="finished_goods_lot"
    )
    dispatches = relationship(
        "Dispatch", back_populates="finished_goods_lot", cascade="all, delete-orphan"
    )
    waste_events = relationship("WasteEvent", back_populates="finished_goods_lot")
