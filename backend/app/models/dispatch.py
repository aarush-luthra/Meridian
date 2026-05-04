from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class Dispatch(Base):
    __tablename__ = "dispatches"

    id: Mapped[int] = mapped_column(primary_key=True)
    finished_goods_lot_id: Mapped[int] = mapped_column(
        ForeignKey("finished_goods_lots.id"), index=True
    )
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), index=True)
    quantity_shipped: Mapped[float] = mapped_column(Numeric(12, 2))
    dispatch_date: Mapped[date] = mapped_column(Date(), index=True)
    invoice_number: Mapped[str] = mapped_column(String(120), index=True)
    transporter_details: Mapped[str] = mapped_column(Text())
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    finished_goods_lot = relationship("FinishedGoodsLot", back_populates="dispatches")
    customer = relationship("Customer", back_populates="dispatches")
