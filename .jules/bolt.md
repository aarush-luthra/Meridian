## 2024-04-29 - Selectinload vs Joinedload in SQLAlchemy
**Learning:** When eagerly loading multiple one-to-many relationships (collections) in SQLAlchemy, using `joinedload()` can cause a severe Cartesian product (row explosion) leading to significant performance issues. `selectinload()` is much more efficient for 1-to-many relationships as it issues a second SELECT statement with an IN clause rather than joining all rows.
**Action:** When optimizing backend queries, prefer `selectinload()` over `joinedload()` for collection (one-to-many) relationships to prevent Cartesian products.
