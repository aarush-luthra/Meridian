# Meridian Context

## Project Snapshot

Meridian is a supply chain traceability SaaS for small pickle and food manufacturers in India. The product is built around lot-level traceability and factory-friendly workflows rather than enterprise ERP complexity.

The target user is a small manufacturer who needs to:

- track which supplier sent which ingredient lot
- link ingredient lots to production batches
- generate finished goods lots
- record dispatch to customers
- respond quickly to audits, complaints, recalls, and expiry risk

## Current Product State

Meridian already covers all five planned phases at a functional level.

Implemented:

- Supplier management
- Raw material lot intake with `RM-YYYY-MM-XXXX`
- Production batches linked to raw lots
- Finished goods lots with `FG-YYYY-MM-XXXX`
- Customer management
- Dispatch tracking with partial shipments and remaining balance
- Forward traceability
- Backward traceability
- QC results and hold/release
- Document uploads
- PDF compliance exports
- Lot-level inventory tracking
- FEFO recommendations
- Expiry alerts
- Waste recording
- Analytics for supplier quality, yield, expiry risk, and dispatch trends

## Current UX Reality

The backend capabilities are ahead of the user experience.

Most important known issues:

- new users are not guided through the correct workflow order
- empty states do not explain what to do
- traceability is implemented but not presented as the hero feature
- QC hold/release needs stronger visual clarity
- expiry and FEFO are passive instead of action-driven
- compliance exports are not discoverable enough

## Core Workflow Meridian Must Keep Reinforcing

The product has a natural operational chain:

1. Create supplier
2. Receive raw material lot
3. Create production batch using raw material lots
4. Generate finished goods lot
5. Dispatch to customers
6. Run traceability when needed

Any UX changes should make this order clearer, not more abstract.

## Why Meridian Matters

The product should help small manufacturers:

- reduce recall response time
- reduce waste through FEFO and expiry visibility
- improve stock accuracy through lot balance tracking
- create audit-ready records quickly
- identify supplier quality issues
- understand batch yield and dispatch performance

## Engineering Context

Current stack:

- FastAPI backend
- React + Tailwind frontend
- PostgreSQL-oriented schema
- JWT-based auth
- local document storage for uploaded files

Repository also includes:

- backend tests with pytest
- frontend tests with Vitest
- frontend production build support
- demo seed script
- docker-compose file for local Postgres

## Validation Status

Validated successfully:

- backend automated tests
- frontend automated tests
- backend compile/import checks
- frontend production build
- live smoke flow against a running FastAPI server and temporary local DB

Known unresolved engineering issue:

- the local environment’s bcrypt/passlib combination causes the real password login endpoint to fail during hashing, even though the rest of the app works

## Best Next Moves

If resuming work in a future session, focus first on:

1. fixing the local auth hashing/runtime issue
2. improving onboarding and empty states
3. surfacing traceability as a primary dashboard action
4. improving QC status visibility
5. making expiry/FEFO recommendations actionable
6. increasing compliance export discoverability

## File Purpose

This document exists so a future AI session can quickly understand:

- what Meridian is
- what is already built
- what the most important unresolved issues are
- where the next highest-value product work should go
