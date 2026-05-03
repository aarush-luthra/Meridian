from datetime import date, timedelta


def test_end_to_end_traceability_and_dispatch(client):
    supplier = client.post(
        "/api/suppliers",
        json={
            "name": "Konkan Mango Farms",
            "contact_information": "+91-9876543210",
            "fssai_license_number": "FSSAI-12345678901234",
            "address": "Ratnagiri, Maharashtra",
            "ingredient_types_supplied": "Mango, Salt",
        },
    )
    assert supplier.status_code == 201
    supplier_id = supplier.json()["id"]

    raw_lot = client.post(
        "/api/raw-material-lots",
        json={
            "supplier_id": supplier_id,
            "ingredient_name": "Mango",
            "supplier_batch_number": "SUP-MG-001",
            "quantity_received": 100,
            "unit": "kg",
            "best_before_date": (date.today() + timedelta(days=120)).isoformat(),
            "storage_location": "Cold Room A",
            "received_at": date.today().isoformat(),
        },
    )
    assert raw_lot.status_code == 201
    raw_lot_body = raw_lot.json()
    assert raw_lot_body["lot_id"].startswith("RM-")

    batch = client.post(
        "/api/production-batches",
        json={
            "batch_name": "Mango Pickle Batch 001",
            "production_date": date.today().isoformat(),
            "operator_name": "Anita",
            "product_name": "Mango Pickle",
            "quantity_produced": 80,
            "unit": "kg",
            "materials": [
                {
                    "raw_material_lot_id": raw_lot_body["id"],
                    "quantity_used": 60,
                }
            ],
        },
    )
    assert batch.status_code == 201
    batch_body = batch.json()
    assert batch_body["finished_goods_lot"]["lot_id"].startswith("FG-")
    fg_id = batch_body["finished_goods_lot"]["id"]
    fg_code = batch_body["finished_goods_lot"]["lot_id"]

    customer = client.post(
        "/api/customers",
        json={
            "name": "FreshCart Retail",
            "customer_type": "Retailer",
            "contact_information": "+91-9988776655",
            "address": "Pune, Maharashtra",
            "gstin": "27ABCDE1234F1Z5",
            "linked_supplier_id": None,
        },
    )
    assert customer.status_code == 201
    customer_id = customer.json()["id"]

    dispatch = client.post(
        "/api/dispatches",
        json={
            "finished_goods_lot_id": fg_id,
            "customer_id": customer_id,
            "quantity_shipped": 25,
            "dispatch_date": date.today().isoformat(),
            "invoice_number": "INV-001",
            "transporter_details": "Meridian Logistics",
        },
    )
    assert dispatch.status_code == 201

    forward_trace = client.get(
        f"/api/traceability/forward/raw-material/{raw_lot_body['lot_id']}"
    )
    assert forward_trace.status_code == 200
    forward_body = forward_trace.json()
    assert (
        forward_body["downstream_batches"][0]["finished_goods_lot"]["lot_id"] == fg_code
    )
    assert (
        forward_body["downstream_batches"][0]["customer_dispatches"][0]["customer_name"]
        == "FreshCart Retail"
    )

    backward_trace = client.get(f"/api/traceability/backward/finished-goods/{fg_code}")
    assert backward_trace.status_code == 200
    backward_body = backward_trace.json()
    assert (
        backward_body["production_batch"]["raw_material_lots"][0]["supplier"]["name"]
        == "Konkan Mango Farms"
    )


def test_inventory_quality_and_analytics(client):
    supplier = client.post(
        "/api/suppliers",
        json={
            "name": "Spice Route Traders",
            "contact_information": "+91-9123456780",
            "fssai_license_number": "FSSAI-99999999999999",
            "address": "Erode, Tamil Nadu",
            "ingredient_types_supplied": "Turmeric, Chilli Powder",
        },
    ).json()

    raw_lot = client.post(
        "/api/raw-material-lots",
        json={
            "supplier_id": supplier["id"],
            "ingredient_name": "Turmeric",
            "supplier_batch_number": "TRM-778",
            "quantity_received": 50,
            "unit": "kg",
            "best_before_date": (date.today() + timedelta(days=10)).isoformat(),
            "storage_location": "Dry Store B",
            "received_at": date.today().isoformat(),
        },
    ).json()

    qc = client.post(
        "/api/quality/qc-results",
        json={
            "raw_material_lot_id": raw_lot["id"],
            "tested_by": "Rahul",
            "test_date": date.today().isoformat(),
            "status": "hold",
            "parameters_checked": "Moisture, color, adulteration",
            "remarks": "Awaiting supplier COA",
            "hold_reason": "COA missing",
        },
    )
    assert qc.status_code == 201

    release = client.post(f"/api/quality/qc-results/{qc.json()['id']}/release")
    assert release.status_code == 200
    assert release.json()["status"] == "released"

    waste = client.post(
        "/api/inventory/waste",
        json={
            "raw_material_lot_id": raw_lot["id"],
            "finished_goods_lot_id": None,
            "quantity": 5,
            "unit": "kg",
            "reason": "Moisture damage in storage",
            "event_date": date.today().isoformat(),
        },
    )
    assert waste.status_code == 201

    inventory = client.get("/api/inventory/overview")
    assert inventory.status_code == 200
    inventory_body = inventory.json()
    assert inventory_body["raw_materials"][0]["remaining_quantity"] == 45.0
    assert len(inventory_body["expiry_alerts"]) == 1

    analytics = client.get("/api/analytics/dashboard")
    assert analytics.status_code == 200
    analytics_body = analytics.json()
    assert (
        analytics_body["supplier_quality_scores"][0]["supplier_name"]
        == "Spice Route Traders"
    )
