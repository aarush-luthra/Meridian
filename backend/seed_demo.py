from datetime import date, timedelta

from sqlalchemy.orm import Session

import app.models  # noqa: F401
from app.db.session import Base, SessionLocal, engine
from app.models.customer import Customer
from app.models.dispatch import Dispatch
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.production_batch import ProductionBatch, ProductionBatchMaterial
from app.models.qc_result import QCResult
from app.models.raw_material_lot import RawMaterialLot
from app.models.supplier import Supplier
from app.services.lot_ids import generate_lot_id


def seed(db: Session) -> None:
    if db.query(Supplier).first():
        print("Seed skipped: data already exists.")
        return

    supplier = Supplier(
        name="Alphonso Agro Collective",
        contact_information="+91-9000000001",
        fssai_license_number="FSSAI-11111111111111",
        address="Ratnagiri, Maharashtra",
        ingredient_types_supplied="Mango, Salt, Chilli Powder",
    )
    customer = Customer(
        name="City Bazaar Distribution",
        customer_type="Distributor",
        contact_information="+91-9000000002",
        address="Bengaluru, Karnataka",
        gstin="29ABCDE1234F1Z7",
    )
    db.add_all([supplier, customer])
    db.flush()

    raw_lot = RawMaterialLot(
        lot_id=generate_lot_id(db, RawMaterialLot, "RM", date.today()),
        supplier_id=supplier.id,
        ingredient_name="Mango",
        supplier_batch_number="ALP-MG-2026-01",
        quantity_received=150,
        unit="kg",
        best_before_date=date.today() + timedelta(days=90),
        storage_location="Cold Room 1",
        received_at=date.today(),
    )
    db.add(raw_lot)
    db.flush()

    db.add(
        QCResult(
            raw_material_lot_id=raw_lot.id,
            tested_by="Demo QA",
            test_date=date.today(),
            status="pass",
            parameters_checked="Appearance, moisture, acidity",
            remarks="Accepted for production",
            hold_reason=None,
            is_released=False,
        )
    )

    batch = ProductionBatch(
        batch_name="Demo Mango Pickle Batch",
        production_date=date.today(),
        operator_name="Suresh",
        product_name="Mango Pickle",
        quantity_produced=120,
        unit="kg",
    )
    db.add(batch)
    db.flush()

    db.add(
        ProductionBatchMaterial(
            production_batch_id=batch.id,
            raw_material_lot_id=raw_lot.id,
            quantity_used=100,
        )
    )

    fg_lot = FinishedGoodsLot(
        lot_id=generate_lot_id(db, FinishedGoodsLot, "FG", date.today()),
        production_batch_id=batch.id,
        packaged_on=date.today(),
        quantity_available=85,
        unit="kg",
    )
    db.add(fg_lot)
    db.flush()

    db.add(
        Dispatch(
            finished_goods_lot_id=fg_lot.id,
            customer_id=customer.id,
            quantity_shipped=35,
            dispatch_date=date.today(),
            invoice_number="DEMO-INV-001",
            transporter_details="Demo Transport Co.",
        )
    )

    db.commit()
    print("Demo seed completed.")


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as session:
        seed(session)
