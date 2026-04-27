## 2024-04-27 - [Cartesian Product Prevention]
**Learning:** Using `joinedload()` on multiple nested one-to-many relationships (collections) causes severe Cartesian product row explosions in SQLAlchemy, heavily degrading performance.
**Action:** Use `selectinload()` instead of `joinedload()` for eager loading one-to-many (collection) relationships to execute a separate SELECT statement and prevent the row explosion while still avoiding N+1 queries.
