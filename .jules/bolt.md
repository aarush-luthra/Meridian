
## 2024-05-18 - SQLAlchemy N+1 Queries in Inventory Overview
**Learning:** In `inventory_overview(db)`, accessing lazily-loaded relationships like `production_links`, `qc_results`, `waste_events` inside a list comprehension for a whole table generated massive N+1 queries. However, using `joinedload()` on multiple collection relationships creates a massive Cartesian product (row explosion) that can crash memory.
**Action:** Use `selectinload()` from `sqlalchemy.orm` for multiple collection relationships to safely solve N+1 problems without Cartesian products.
