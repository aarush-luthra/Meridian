## 2025-02-28 - SQLAlchemy Collection Loading Optimization
**Learning:** Using `joinedload` for eager loading one-to-many relationships (collections) in SQLAlchemy leads to Cartesian product (row explosion) performance issues because all permutations of parent-child records are fetched in a single large result set.
**Action:** Always prefer `selectinload` for multiple one-to-many relationships (collections). Reserve `joinedload` for many-to-one or one-to-one relationships to ensure efficient querying while preserving application correctness.
