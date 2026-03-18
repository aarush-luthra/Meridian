# Meridian Decisions

## Product Decisions

### 1. Meridian is focused on small manufacturers, not enterprise ERP replacement

Decision:
Meridian is designed for small pickle and regional food manufacturers in India, with simple workflows and minimal configuration.

Why:
The target user is usually underserved by large manufacturing software. They need strong traceability without ERP complexity, long implementation cycles, or heavy customization.

Impact:
The UI should stay direct and task-oriented. Every major feature should work for operators who may not be deeply technical.

### 2. Lot-level traceability is the system core

Decision:
Every major entity in Meridian is structured around lot relationships rather than only master records.

Why:
Traceability in food manufacturing depends on knowing which supplier lot was used in which production batch and where that output was distributed.

Impact:
Raw material lots, production batches, and finished goods lots are treated as first-class records, not secondary metadata.

### 3. Workflow order matters

Decision:
The product assumes a real manufacturing order:
Supplier -> RM Lot -> Production Batch -> Finished Goods Lot -> Dispatch

Why:
This mirrors plant operations and helps preserve valid traceability chains.

Impact:
The product should guide users through this sequence instead of exposing modules as unrelated flat screens.

### 4. Traceability is a product differentiator, not just a report

Decision:
Forward and backward traceability are core workflows, not admin-only features.

Why:
In a recall, complaint, or audit scenario, traceability is the most valuable capability Meridian offers.

Impact:
The UX should surface traceability prominently and make it quick to access from lots and batches.

## Technical Decisions

### 5. FastAPI was chosen for backend speed and structure

Decision:
The backend is implemented in FastAPI.

Why:
FastAPI provides quick iteration, clean API structure, strong typing, and a good fit for modular CRUD plus query-heavy workflows.

Impact:
The codebase is route-driven and relatively easy to expand for future modules like recalls, approvals, or deeper analytics.

### 6. React + Tailwind was chosen for frontend flexibility

Decision:
The frontend is built with React and Tailwind.

Why:
This stack allows fast iteration, flexible layouts, and easy UI refactors while keeping styling close to components.

Impact:
The UI can evolve rapidly, which is useful because the biggest remaining work is around UX quality rather than raw feature count.

### 7. PostgreSQL is the intended primary database

Decision:
The schema is designed for PostgreSQL, even though some tests and smoke flows can run on SQLite.

Why:
PostgreSQL is a better long-term fit for relational integrity, production hosting, and future reporting complexity.

Impact:
Local smoke testing can be flexible, but the production path should stay PostgreSQL-first.

### 8. JWT-based auth is sufficient for the current stage

Decision:
Authentication uses JWT rather than a more complex auth stack.

Why:
The current focus is internal application flow and lot traceability, not external multi-tenant identity sophistication.

Impact:
This is good enough for early-stage controlled usage, but permissions and auth hardening will need more work before broader rollout.

### 9. Local file storage is acceptable for now

Decision:
Document uploads currently use local storage, with future room for S3-style storage.

Why:
This keeps implementation simple while still supporting supplier reports and compliance attachments.

Impact:
The storage abstraction should remain clean enough to replace later without major UX change.

### 10. PDF registers are product deliverables, not optional extras

Decision:
Raw material, production, and distribution PDFs are built into the product.

Why:
Audit-ready records are one of the clearest real-world outcomes for food manufacturers using Meridian.

Impact:
Export discoverability should be treated as part of the main product UX, not hidden utility behavior.

## UX Decisions So Far

### 11. Start with a single dashboard shell before polishing workflow

Decision:
The current frontend groups modules into one operator dashboard.

Why:
This made it possible to ship broad phase coverage quickly without over-investing in navigation architecture too early.

Impact:
Now that feature coverage exists, the next design phase should focus on navigation, onboarding, and action prioritization.

### 12. Build functional completeness first, then optimize usability

Decision:
The system prioritized traceability logic, inventory rules, dispatch balance, and QC workflows before deeper UX refinement.

Why:
Without correct data relationships, good UX would be cosmetic. The product needed a solid operational model first.

Impact:
Meridian now has a strong base, but the next wave of work should be mostly UX-led.
