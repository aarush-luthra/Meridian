## 2024-05-24 - [Avoid Cartesian Product in SQLAlchemy Collections]
**Learning:** Using `joinedload()` for nested one-to-many relationships (e.g., `Supplier.raw_material_lots` -> `RawMaterialLot.qc_results`) causes severe Cartesian product (row explosion) performance issues in SQLAlchemy, particularly when loading all records without limits.
**Action:** Always use `selectinload()` instead of `joinedload()` when eagerly loading collection (one-to-many) relationships to emit separate optimized queries and prevent massive memory consumption.
