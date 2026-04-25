## 2025-04-25 - Prevent Cartesian Product in Analytics Dashboard
**Learning:** Using `joinedload()` for multiple nested one-to-many relationships (`Supplier.raw_material_lots` and `RawMaterialLot.qc_results`) creates a Cartesian product, leading to severe row explosion, high memory usage, and CPU overhead during SQLAlchemy's deduplication process, especially when querying all records for an analytics dashboard.
**Action:** Use `selectinload()` instead of `joinedload()` when eagerly loading collections (one-to-many relationships) to emit separate, more efficient SQL queries.
