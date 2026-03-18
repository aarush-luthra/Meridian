from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session


def generate_lot_id(db: Session, model: type, prefix: str, reference_date: date) -> str:
    year_month = f"{reference_date.year:04d}-{reference_date.month:02d}"
    count = (
        db.query(func.count(model.id))
        .filter(model.lot_id.like(f"{prefix}-{year_month}-%"))
        .scalar()
    )
    sequence = int(count or 0) + 1
    return f"{prefix}-{year_month}-{sequence:04d}"
