from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.time import utc_now
from app.db.session import Base


class LotDocument(Base):
    __tablename__ = "lot_documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    raw_material_lot_id: Mapped[int] = mapped_column(
        ForeignKey("raw_material_lots.id"), index=True
    )
    document_type: Mapped[str] = mapped_column(String(64))
    file_name: Mapped[str] = mapped_column(String(255))
    file_path: Mapped[str] = mapped_column(String(500))
    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    raw_material_lot = relationship("RawMaterialLot", back_populates="documents")
