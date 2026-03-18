# Meridian Progress

## Status Summary

Meridian has progressed from a Phase 1 traceability engine into a broader working product that covers supplier intake, production linkage, finished goods tracking, dispatch, traceability, quality workflows, compliance exports, inventory controls, and basic analytics.

The current state is best described as:

- feature-complete for the planned five phases at a functional level
- operationally useful for demos and internal validation
- not yet fully polished for production rollout to real factory users

## What Is Built

### Phase 1: Core Traceability Engine

Completed:

- Supplier registry
- Raw material lot intake with `RM-YYYY-MM-XXXX`
- Production batch creation linked to consumed lots
- Finished goods lot generation with `FG-YYYY-MM-XXXX`
- Lot-level relationships across supplier, raw material, production, and finished goods

### Phase 2: Dispatch and Distribution Tracking

Completed:

- Customer registry
- Dispatch creation
- Partial dispatch support
- Remaining finished goods balance tracking
- Distribution history by lot

### Phase 3: Traceability Engine

Completed:

- Forward traceability API
- Backward traceability API
- Traceability UI inputs for searching lineage
- Output views that connect lots, batches, and customers

### Phase 4: Quality and Compliance

Completed:

- QC result capture for ingredient lots
- Hold and release workflow
- Document upload support for supplier reports
- PDF exports for raw material, production, and distribution registers

### Phase 5: Inventory and Analytics

Completed:

- Lot-level inventory tracking
- FEFO recommendations
- Expiry alerts
- Waste tracking
- Analytics for supplier quality, yield, expiry risk, and dispatch trends

## Engineering Progress

Completed:

- FastAPI backend with modular route structure
- React + Tailwind frontend dashboard
- PostgreSQL-ready schema
- JWT-based auth flow
- Local file storage support
- Automated backend tests
- Automated frontend tests
- Frontend build pipeline
- Demo seed script
- Local docker-compose file for PostgreSQL

## In Progress

The following areas are not unfinished in code, but still in-progress from a product maturity perspective:

- improving onboarding and first-run user guidance
- improving information architecture so traceability is treated as a primary action
- clarifying compliance states like QC hold and release
- turning passive alerts into actionable workflows
- improving the discoverability of compliance exports
- hardening runtime auth behavior in the local environment where bcrypt/passlib compatibility caused login issues

## What Is Next

### Highest Priority

- Fix the local auth environment issue affecting real password login
- Add workflow guidance across the UI
- Improve empty states with contextual next-step instructions
- Surface traceability as a top-level workflow

### Product UX Improvements

- Add persistent workflow progress indicator
- Add first-run wizard for the supplier -> RM lot -> production -> FG lot -> dispatch path
- Add stronger lot status badges and confirmation UX for high-stakes actions
- Add active expiry and FEFO call-to-action panels
- Make PDF compliance exports more prominent

### Production Hardening

- Add database migrations
- Improve auth and permission model
- Add more end-to-end testing against real PostgreSQL
- Add deployment and environment management
- Improve monitoring, logging, and backup strategy

## Current Confidence

Confidence is high in the core data model and traceability relationships. Confidence is moderate in operator usability because the main product gaps are now workflow clarity and information presentation, not missing backend functionality.
