# Meridian: Supply Chain Traceability SaaS

Meridian is a purpose-built traceability and inventory management system designed for small-to-medium pickle and packaged food manufacturers in India. It bridges the gap between manual paper registers and heavyweight enterprise ERPs, focusing on FSSAI-aligned compliance and lot-level accountability.

---

## Core Capabilities

Meridian operates across the entire factory flow to answer the critical question: **"What went into this batch, and where did it go?"**

### 📦 Inbound Operations
- **Supplier Registry**: Track FSSAI licenses, ingredient categories, and contact details.
- **Material Intake (GRN)**: Log incoming raw material lots with unique `RM-YYYY-MM-XXXX` identifiers.
- **Quality Control**: Integrated QC hold/release workflows for ingredient lots.

### 🏭 Production Floor
- **Batch Traceability**: Link multiple raw material lots to a production batch.
- **Finished Goods**: Auto-generate `FG-YYYY-MM-XXXX` lots directly from batch completions.
- **Yield Monitoring**: Real-time visibility into production efficiency and output quality.

### 🚚 Outbound & Compliance
- **Dispatch Tracking**: Record shipments to customers with partial delivery and balance tracking.
- **Traceability Engine**: Instant forward (RM → Customer) and backward (FG → Supplier) lineage queries.
- **Audit-Ready Exports**: Generate PDF registers for Raw Materials, Production, and Distribution.

---

## 🚀 Machine Learning Services

Meridian features a consolidated ML pipeline integrated directly into the backend architecture for advanced operational insights:

1.  **Supplier Risk Prediction**: Analyzes historical lead times and quality failures to flag high-risk intakes.
2.  **Batch Yield Optimization**: Regression models to forecast production output based on ingredient lot profiles.
3.  **Demand Forecasting**: 90-day predictive analytics for inventory planning and stock rotation.

---

## 🛠 Repository Structure

The project is organized as a clean, modular monorepo:

```text
meridian/
├── backend/
│   ├── app/
│   │   ├── api/             # FastAPI routes (Auth, Traceability, Quality, etc.)
│   │   ├── core/            # Config and global utilities
│   │   ├── db/              # SQLAlchemy session and DB management
│   │   ├── models/          # Core domain entities (Supplier, Batch, Lot)
│   │   ├── schemas/         # Pydantic validation models
│   │   └── services/        # Business logic & ML Pipeline controllers
│   ├── data/                # Raw datasets for ML training
│   ├── models_store/        # Trained .pkl models and weights
│   ├── scripts/             # Database seeding and utility scripts
│   ├── tests/               # Pytest suite
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/      # Feature-scoped UI (common/, grn/, traceability/)
│   │   ├── pages/           # High-level route views (DashboardHome)
│   │   ├── lib/             # API client and local utilities
│   │   └── features/        # Prepared domain-specific logic modules
│   ├── tailwind.config.js   # Design system configuration
│   └── package.json         # React + Vite dependencies
└── README.md                # Project entry point
```

---

## ⚙️ Getting Started

### Backend Setup (FastAPI)
1.  Navigate to `/backend`.
2.  Install dependencies: `pip install -r requirements.txt`.
3.  Set up environment: `cp .env.example .env`.
4.  Run the server: `uvicorn app.main:app --reload`.
5.  Seed demo data: `python scripts/seed_demo.py`.

### Frontend Setup (React + Vite)
1.  Navigate to `/frontend`.
2.  Install dependencies: `npm install`.
3.  Run the dev server: `npm run dev`.
4.  Build for production: `npm run build`.

---

## 🛡 Tech Stack
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL-ready.
- **Machine Learning**: Scikit-learn (Tabular), Apple MLX (Inference Acceleration).
- **Frontend**: React, Tailwind CSS, Vite.
- **Auth**: JWT-based secure sessions.

---

## 📈 Quality & Validation
Meridian maintains high code quality with automated verification:
- **Backend**: `pytest` for API and service layer validation.
- **Frontend**: `Vitest` for component testing.
- **Production Readiness**: Automated build checks and import validation.
