from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class WasteEvent(Base):
    __tablename__ = "waste_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    raw_material_lot_id: Mapped[int | None] = mapped_column(
        ForeignKey("raw_material_lots.id"), nullable=True, index=True
    )
    finished_goods_lot_id: Mapped[int | None] = mapped_column(
        ForeignKey("finished_goods_lots.id"), nullable=True, index=True
    )
    quantity: Mapped[float] = mapped_column(Numeric(12, 2))
    unit: Mapped[str] = mapped_column(String(32))
    reason: Mapped[str] = mapped_column(Text())
    event_date: Mapped[date] = mapped_column(Date(), index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    raw_material_lot = relationship("RawMaterialLot", back_populates="waste_events")
    finished_goods_lot = relationship("FinishedGoodsLot", back_populates="waste_events")
