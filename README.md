# AuditIQ: Invoice Risk Intelligence Platform

AuditIQ is a lightweight AI-style risk intelligence platform that simulates how finance and fraud operations teams review suspicious invoices and payment activity.

The project combines synthetic invoice/payment data generation, risk scoring, data quality checks, an API layer, and a reviewer dashboard.

---

## What this project does

- Generates synthetic invoice/payment transactions
- Injects fraud-like risk patterns
- Scores transactions using rule-based risk logic
- Produces reviewer-ready risk explanations
- Runs data quality checks
- Exposes a FastAPI scoring endpoint
- Provides a Streamlit dashboard for review and monitoring

---

## Tech Stack

- Python 3.10
- Pandas
- FastAPI
- Streamlit
- Pydantic
- Pytest
- Git / GitHub

---

## Project Flow

text
Synthetic Invoice Data
        ↓
Risk Scoring Engine
        ↓
Data Quality Checks
        ↓
FastAPI Scoring API
        ↓
Streamlit Reviewer Dashboard