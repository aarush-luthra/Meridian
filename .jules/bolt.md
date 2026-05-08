## 2024-06-25 - SQLAlchemy Cartesian Product Row Explosion
**Learning:** Using `joinedload` for multiple one-to-many relationships or chained one-to-many relationships in SQLAlchemy queries causes a severe Cartesian product row explosion, fetching massive amounts of redundant data and slowing down queries significantly.
**Action:** Always use `selectinload` when eager loading collections (one-to-many relationships) to emit a separate, efficient IN query, while reserving `joinedload` for one-to-one or many-to-one relationships.
