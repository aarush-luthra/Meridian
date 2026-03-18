CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE suppliers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    contact_information VARCHAR(255) NOT NULL,
    fssai_license_number VARCHAR(100) UNIQUE NOT NULL,
    address TEXT NOT NULL,
    ingredient_types_supplied TEXT NOT NULL
);

CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    customer_type VARCHAR(64) NOT NULL,
    contact_information VARCHAR(255) NOT NULL,
    address TEXT NOT NULL,
    gstin VARCHAR(32),
    linked_supplier_id INTEGER REFERENCES suppliers(id)
);

CREATE TABLE raw_material_lots (
    id SERIAL PRIMARY KEY,
    lot_id VARCHAR(32) UNIQUE NOT NULL,
    supplier_id INTEGER NOT NULL REFERENCES suppliers(id),
    ingredient_name VARCHAR(120) NOT NULL,
    supplier_batch_number VARCHAR(120) NOT NULL,
    quantity_received NUMERIC(12, 2) NOT NULL,
    unit VARCHAR(32) NOT NULL,
    best_before_date DATE NOT NULL,
    storage_location VARCHAR(120) NOT NULL,
    received_at DATE NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE production_batches (
    id SERIAL PRIMARY KEY,
    batch_name VARCHAR(255) NOT NULL,
    production_date DATE NOT NULL,
    operator_name VARCHAR(255) NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    quantity_produced NUMERIC(12, 2) NOT NULL,
    unit VARCHAR(32) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE production_batch_materials (
    id SERIAL PRIMARY KEY,
    production_batch_id INTEGER NOT NULL REFERENCES production_batches(id),
    raw_material_lot_id INTEGER NOT NULL REFERENCES raw_material_lots(id),
    quantity_used NUMERIC(12, 2) NOT NULL,
    CONSTRAINT uq_batch_material UNIQUE (production_batch_id, raw_material_lot_id)
);

CREATE TABLE finished_goods_lots (
    id SERIAL PRIMARY KEY,
    lot_id VARCHAR(32) UNIQUE NOT NULL,
    production_batch_id INTEGER NOT NULL UNIQUE REFERENCES production_batches(id),
    packaged_on DATE NOT NULL,
    quantity_available NUMERIC(12, 2) NOT NULL,
    unit VARCHAR(32) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE dispatches (
    id SERIAL PRIMARY KEY,
    finished_goods_lot_id INTEGER NOT NULL REFERENCES finished_goods_lots(id),
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    quantity_shipped NUMERIC(12, 2) NOT NULL,
    dispatch_date DATE NOT NULL,
    invoice_number VARCHAR(120) NOT NULL,
    transporter_details TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE qc_results (
    id SERIAL PRIMARY KEY,
    raw_material_lot_id INTEGER NOT NULL REFERENCES raw_material_lots(id),
    tested_by VARCHAR(255) NOT NULL,
    test_date DATE NOT NULL,
    status VARCHAR(32) NOT NULL,
    parameters_checked TEXT NOT NULL,
    remarks TEXT,
    hold_reason TEXT,
    is_released BOOLEAN NOT NULL DEFAULT FALSE,
    released_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE lot_documents (
    id SERIAL PRIMARY KEY,
    raw_material_lot_id INTEGER NOT NULL REFERENCES raw_material_lots(id),
    document_type VARCHAR(64) NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    uploaded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE waste_events (
    id SERIAL PRIMARY KEY,
    raw_material_lot_id INTEGER REFERENCES raw_material_lots(id),
    finished_goods_lot_id INTEGER REFERENCES finished_goods_lots(id),
    quantity NUMERIC(12, 2) NOT NULL,
    unit VARCHAR(32) NOT NULL,
    reason TEXT NOT NULL,
    event_date DATE NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
