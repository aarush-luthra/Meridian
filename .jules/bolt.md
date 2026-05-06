## 2024-05-06 - Replace joinedload with selectinload in Collections
**Learning:** When eagerly loading multiple one-to-many relationships (collections) in SQLAlchemy, using `joinedload()` causes severe Cartesian product (row explosion) performance issues because SQLAlchemy attempts to resolve all combinations of rows in a single query.
**Action:** Always use `selectinload()` instead of `joinedload()` for collection relationships to prevent performance bottlenecks. `selectinload` issues a separate query with an IN clause, which scales much better.
