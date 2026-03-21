import os
import sys
import pandas as pd
from datetime import date, timedelta
import random

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__))))

from app.db.session import SessionLocal, engine, Base
from app.models.customer import Customer
from app.models.dispatch import Dispatch
from app.models.finished_goods_lot import FinishedGoodsLot
from app.models.production_batch import ProductionBatch, ProductionBatchMaterial
from app.models.qc_result import QCResult
from app.models.raw_material_lot import RawMaterialLot
from app.models.supplier import Supplier
from app.services.lot_ids import generate_lot_id

RAW_DIR = "../ml_pipeline/data/raw/"

def seed_from_csv():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    print("Loading CSVs...")
    try:
        df_suppliers = pd.read_csv(os.path.join(RAW_DIR, "dim_fornecedor.csv"), engine='python', encoding='utf-8', nrows=500)
        df_products = pd.read_csv(os.path.join(RAW_DIR, "dim_produto.csv"), engine='python', encoding='utf-8', nrows=500)
        df_production = pd.read_csv(os.path.join(RAW_DIR, "fato_producao.csv"), engine='python', encoding='utf-8', nrows=500)
    except Exception as e:
        print(f"Error loading CSVs: {e}")
        return

    # 1. Insert Suppliers
    print("Seeding Suppliers...")
    supplier_map = {}
    for _, row in df_suppliers.iterrows():
        # Maps Kaggle supplier schema to Meridian ORM
        supplier = Supplier(
            name=str(row['nome_fornecedor']),
            contact_information=f"+91-{random.randint(9000000000, 9999999999)}",
            fssai_license_number=f"FSSAI-{random.randint(10000000000000, 99999999999999)}",
            address=str(row['pais']),
            ingredient_types_supplied=str(row['tipo_produto']),
        )
        db.add(supplier)
        db.flush()
        supplier_map[row['id_fornecedor']] = supplier

    # 2. Insert Products
    # dim_produto has: id_produto, nome_produto...
    product_map = {}
    for _, row in df_products.iterrows():
        product_map[row['id_produto']] = str(row['nome_produto'])

    # 3. Create customers for dispatches
    customer = Customer(
        name="Global Retail Partners",
        customer_type="Retailer",
        contact_information="+91-8000000001",
        address="Mumbai, MH",
        gstin="27ABCDE1234F1Z5",
    )
    db.add(customer)
    db.flush()

    # 4. Insert Production Data (Batches, RM Lots, FG Lots, Dispatches)
    # To keep DB size manageable, pick top 100 random productions
    print("Seeding Production Batches and Lots...")
    df_prod_sample = df_production.sample(min(100, len(df_production)), random_state=42)
    
    # Needs a default supplier since production doesn't link directly to supplier in the CSV
    default_supplier = list(supplier_map.values())[0] if supplier_map else None

    for idx, row in df_prod_sample.iterrows():
        prod_date = date.today() - timedelta(days=random.randint(1, 60))
        prod_name = product_map.get(row['id_produto'], 'Unknown Product')
        
        # Fake a RM Lot for the batch
        rm_lot = RawMaterialLot(
            lot_id=generate_lot_id(db, RawMaterialLot, "RM", prod_date - timedelta(days=5)),
            supplier_id=default_supplier.id if default_supplier else 1,
            ingredient_name="Cocoa/Ingredient Base",
            supplier_batch_number=f"RM-{random.randint(1000, 9999)}",
            quantity_received=float(row['qtde_produzida']) * 1.5 + 10,
            unit="kg",
            best_before_date=prod_date + timedelta(days=180),
            storage_location="Warehouse 1",
            received_at=prod_date - timedelta(days=5),
        )
        db.add(rm_lot)
        db.flush()

        # Fake a passing QC result
        db.add(QCResult(
            raw_material_lot_id=rm_lot.id,
            tested_by="Automated QA",
            test_date=prod_date - timedelta(days=4),
            status="released",
            parameters_checked="Visual, Moisture",
            remarks="Passed",
            is_released=True,
        ))

        # Create Production Batch
        batch = ProductionBatch(
            batch_name=f"Batch {row['id_producao'][:6]}",
            production_date=prod_date,
            operator_name=f"Operator {row['id_filial']}",
            product_name=prod_name,
            quantity_produced=float(row['qtde_produzida']),
            unit="kg",
        )
        db.add(batch)
        db.flush()

        # Link RM Lot to Batch
        db.add(ProductionBatchMaterial(
            production_batch_id=batch.id,
            raw_material_lot_id=rm_lot.id,
            quantity_used=float(row['qtde_produzida']) * 1.05,
        ))

        # Create FG Lot
        fg_lot = FinishedGoodsLot(
            lot_id=generate_lot_id(db, FinishedGoodsLot, "FG", prod_date),
            production_batch_id=batch.id,
            packaged_on=prod_date,
            quantity_available=float(row['qtde_produzida']),
            unit="units",
        )
        db.add(fg_lot)
        db.flush()
        
        # Create Dispatch occasionally (80% chance)
        if random.random() < 0.8:
            db.add(Dispatch(
                finished_goods_lot_id=fg_lot.id,
                customer_id=customer.id,
                quantity_shipped=float(row['qtde_produzida']) * 0.9,
                dispatch_date=prod_date + timedelta(days=random.randint(1, 5)),
                invoice_number=f"INV-{random.randint(10000, 99999)}",
                transporter_details="Kaggle Logistics Express",
            ))

    db.commit()
    print("Database seeding from CSV successfully completed!")

if __name__ == "__main__":
    seed_from_csv()
