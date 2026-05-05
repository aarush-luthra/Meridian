## 2024-05-24 - SQLAlchemy Row Explosion from joinedload
**Learning:** Using `joinedload` for multiple one-to-many relationships (collections) in SQLAlchemy leads to a severe Cartesian product (row explosion) performance issue, multiplying the number of returned rows drastically before filtering.
**Action:** Always use `selectinload()` rather than `joinedload()` when eagerly loading collections (one-to-many relationships). `joinedload` is best suited only for many-to-one or one-to-one relationships.
