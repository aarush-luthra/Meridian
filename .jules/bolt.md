## 2024-05-09 - Avoid Cartesian Products with SQLAlchemy `joinedload` on Collections
**Learning:** Using `joinedload()` to eagerly load multiple one-to-many relationships (collections) in SQLAlchemy creates a severe Cartesian product (row explosion), multiplying the number of rows returned by the database.
**Action:** Always use `selectinload()` rather than `joinedload()` for collection relationships to issue a separate, highly efficient query for each collection, thereby improving query performance significantly.
