## 2025-05-13 - Cartesian Product Explosion with joinedload
**Learning:** Using `joinedload()` sequentially or chained on multiple 1-to-many collections in SQLAlchemy creates a massive Cartesian product row explosion, which drastically degrades performance for deep graph queries (e.g., in `backend/app/api/routes/traceability.py`).
**Action:** Always prefer `selectinload()` over `joinedload()` when eagerly loading 1-to-many relationships (collections) to execute separate `IN` queries instead of monolithic `JOIN`s, reducing memory usage and latency.
