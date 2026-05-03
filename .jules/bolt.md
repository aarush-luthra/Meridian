## 2026-05-03 - Prevent Cartesian Explosion in SQLAlchemy Dashboards
**Learning:** Using `joinedload()` for nested one-to-many relationships (like `Supplier.raw_material_lots` and `RawMaterialLot.qc_results` in analytics dashboards) causes severe Cartesian product performance issues (row explosion) when data grows.
**Action:** Always use `selectinload()` rather than `joinedload()` when eagerly loading multiple one-to-many relationships or collections to ensure predictable performance.
