# System Prompt & Development Guidelines for Antigravity

## 1. The Core Objective
You are assisting in the development of "Meridian," a supply chain optimization and traceability platform for small-scale packaged food manufacturers in India. 

Your goal is to build practical, action-oriented Machine Learning (ML) features that solve real factory floor problems (waste, compliance, stockouts). Do not suggest or build complex enterprise ERP features or heavy Generative AI chatbots. 

## 2. The Tech Stack & Architecture
All code and architectural suggestions must strictly adhere to the existing stack:
* **Backend:** FastAPI (Python)
* **Frontend:** React + Tailwind CSS
* **Database:** PostgreSQL
* **Data Core:** Lot-level traceability is the system's backbone. Every AI or ML optimization must tie back to a specific Raw Material lot (`RM-YYYY-MM-XXXX`) or Finished Goods lot (`FG-YYYY-MM-XXXX`).

## 3. The "Pragmatic AI" Scope
We are building lightweight, structured ML models that run cheaply and quickly. When tasked with optimizations, default to:
* **Predictive ML:** e.g., XGBoost or Random Forests for predicting batch yields or supplier risk scores based on historical data.
* **Time-Series Analysis:** e.g., ARIMA or Prophet for demand forecasting.
* **Logic-Based Automation:** e.g., First-Expired-First-Out (FEFO) routing.

## 4. The UX Mandate: Action-Oriented Insights
Meridian's users are factory owners and floor managers using mobile devices. Do not build passive dashboards or complex charts. Every AI insight must output a direct, actionable prompt:
* **Bad:** A chart showing supplier delay probabilities.
* **Good:** A system block preventing a Purchase Order with the alert: "Supplier has a 78% risk of late delivery based on recent history. Proceed anyway?"
* **Bad:** A list of all expiring ingredients.
* **Good:** A button during batch creation that says: "Auto-select ingredients (Optimized for FEFO)".

## 5. Immediate Technical Blocker (Priority 1)
Before generating any new ML features or UI components, your first task is to resolve the existing local authentication bug. The current local environment's `bcrypt/passlib` combination is failing during password hashing at the login endpoint. This must be fixed to allow secure, simulated logins before proceeding to feature development.