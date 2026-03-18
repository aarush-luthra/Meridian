# Meridian

Meridian is a supply chain traceability SaaS designed for small pickle and food manufacturers in India. It helps factories track ingredients, production, packaging, quality, dispatch, and inventory at the lot level so they can answer a simple but critical question at any time: what went into this product, and where did it go?

The product is built around practical food-manufacturing workflows that resemble FSSAI-aligned operations. Meridian is not aimed at large enterprise manufacturers with dedicated ERP teams. It is designed for smaller operators who often rely on paper registers, WhatsApp coordination, and spreadsheets, but still need strong traceability and compliance discipline.

## Who Meridian Is For

Meridian is intended for:

- small pickle manufacturers
- regional packaged food businesses
- contract food processors
- operations supervisors and plant managers
- quality teams handling lot release and compliance records
- founders who need audit-ready records without buying a heavyweight ERP

## Core Value Proposition

Meridian gives manufacturers a single system to:

- record suppliers and incoming ingredient lots
- link raw material lots to production batches
- auto-generate finished goods lots
- dispatch stock to customers with balance tracking
- run forward and backward traceability
- manage QC hold and release workflows
- store supporting documents
- generate compliance-ready PDF registers
- monitor FEFO, expiry risk, waste, and lot-level inventory

In practice, this means better recall readiness, better stock discipline, less expiry waste, and faster response during audits or quality incidents.

## What Is Built

### Traceability Backbone

- Supplier management with FSSAI license number, contact details, address, and ingredient categories
- Raw material lot intake with unique IDs in `RM-YYYY-MM-XXXX`
- Production batches linked to consumed raw material lots
- Auto-generated finished goods lots in `FG-YYYY-MM-XXXX`
- Customer management for distributors, retailers, supermarkets, and e-commerce channels
- Dispatch tracking with partial shipment support and remaining lot balance

### Traceability Queries

- Forward traceability from raw material lot to production batch, finished goods lot, and customer dispatches
- Backward traceability from finished goods lot to production batch, input raw material lots, and suppliers

### Quality and Compliance

- QC result capture for ingredient lots
- Hold and release workflow for controlled lots
- Document uploads for supplier reports and supporting files
- PDF exports for raw material, production, and distribution registers

### Inventory and Analytics

- Lot-level inventory visibility
- FEFO recommendations
- Expiry alerts
- Waste recording
- Analytics for supplier quality, batch yield, expiry risk, and dispatch trends

## Current Product Gaps

The product engine is functional, but the user experience still needs work in a few important areas:

- new users are not guided through the required workflow order
- empty states do not explain what to do next
- traceability is implemented but not prominently surfaced as the hero workflow
- QC hold and release needs stronger visual treatment and clearer compliance messaging
- expiry and FEFO signals are visible but not action-oriented enough
- compliance exports are available but not prominent enough in the interface

## Tech Stack

- Backend: FastAPI + SQLAlchemy
- Frontend: React + Tailwind
- Database: PostgreSQL-ready schema
- Auth: JWT-based authentication
- File storage: local storage today, with room for S3-style storage later

## Validation Completed

The repository currently has working automated checks:

- backend pytest suite
- frontend Vitest suite
- frontend production build
- backend import and compile checks
- live server smoke testing against a temporary local database

## Repository Documents

- [README.md](/Users/aarushluthra/Documents/Meridian/README.md): project overview
- [PROGRESS.md](/Users/aarushluthra/Documents/Meridian/PROGRESS.md): delivery status and next steps
- [DECISIONS.md](/Users/aarushluthra/Documents/Meridian/DECISIONS.md): technical and product decisions
- [PAINPOINTS.md](/Users/aarushluthra/Documents/Meridian/PAINPOINTS.md): prioritized UX and product issues
- [CONTEXT.md](/Users/aarushluthra/Documents/Meridian/CONTEXT.md): quick-start context for future AI sessions
