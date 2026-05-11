## 2023-10-27 - Cartesian Product Explosion with joinedload()
**Learning:** In SQLAlchemy/FastAPI, using `joinedload()` to eagerly load one-to-many relationships (collections) can lead to severe Cartesian product (row explosion) performance issues when chaining multiple joins or querying large datasets.
**Action:** Always use `selectinload()` rather than `joinedload()` for collection (one-to-many) relationships. Reserve `joinedload()` for many-to-one or one-to-one relationships.
