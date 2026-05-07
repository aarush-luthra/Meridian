from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class QCResult(Base):
    __tablename__ = "qc_results"

    id: Mapped[int] = mapped_column(primary_key=True)
    raw_material_lot_id: Mapped[int] = mapped_column(
        ForeignKey("raw_material_lots.id"), index=True
    )
    tested_by: Mapped[str] = mapped_column(String(255))
    test_date: Mapped[date] = mapped_column(Date(), index=True)
    status: Mapped[str] = mapped_column(String(32), index=True)
    parameters_checked: Mapped[str] = mapped_column(Text())
    remarks: Mapped[str | None] = mapped_column(Text(), nullable=True)
    hold_reason: Mapped[str | None] = mapped_column(Text(), nullable=True)
    is_released: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    released_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    raw_material_lot = relationship("RawMaterialLot", back_populates="qc_results")
