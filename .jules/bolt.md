## 2024-05-01 - Cartesian Product Row Explosion in SQLAlchemy
**Learning:** Using `joinedload` for multiple nested one-to-many collections (like Supplier -> raw_material_lots -> qc_results) in analytics queries across the entire table causes a massive Cartesian product row explosion, severely degrading memory and query performance.
**Action:** Always use `selectinload` for eager loading one-to-many relationships, especially on endpoints fetching large datasets like analytics.
