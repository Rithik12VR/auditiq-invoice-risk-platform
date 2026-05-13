# AuditIQ: Invoice Risk Intelligence Platform

AuditIQ is an AI-inspired invoice risk intelligence platform designed to simulate how fraud operations and finance teams identify suspicious payment activity, monitor transactional behavior, and review high-risk invoices in modern enterprise environments. The project combines synthetic transaction generation, risk scoring, data quality validation, backend API services, and an interactive reviewer dashboard into a single end-to-end workflow. The goal of this project is to demonstrate practical backend engineering, data processing, API development, monitoring workflows, and production-style project structuring using Python-based technologies commonly used in modern data and analytics systems.

In large-scale financial systems, transactions and invoices are continuously monitored to identify fraud patterns, operational anomalies, unexpected review spikes, and suspicious activity. Small changes in transaction distribution, unusually high invoice amounts, or abnormal regional behavior can indicate fraud risk, data quality issues, or operational failures. AuditIQ was built to simulate that monitoring and investigation workflow in a simplified but realistic engineering architecture.

The platform begins by generating synthetic invoice and transaction data that mimics payment activity across multiple vendors and regions. Fraud-like patterns are intentionally injected into the dataset to simulate high-risk scenarios. The generated data is then processed through a rule-based risk scoring engine that evaluates transactions using multiple risk indicators such as invoice amount thresholds, fraud-pattern matches, manual review flags, and regional sensitivity rules. Each transaction receives a calculated risk score, a risk classification level, and reviewer-friendly explanations describing why the transaction was flagged.

The project also includes a dedicated data quality validation layer that checks for missing columns, duplicate transaction identifiers, invalid values, null records, and schema consistency issues before downstream processing occurs. This simulates the type of validation frameworks commonly implemented in enterprise ETL and analytics pipelines to ensure data reliability and operational stability.

AuditIQ exposes its scoring functionality through a FastAPI backend service, allowing transactions to be scored dynamically using REST APIs. The API layer simulates how enterprise fraud or risk systems expose scoring services to downstream applications, dashboards, or review platforms. The project also includes a Streamlit-based reviewer dashboard that allows users to visualize risk distributions, review flagged transactions, monitor high-risk activity, and inspect reviewer explanations interactively through a browser-based interface.

The architecture of the platform follows a modular engineering approach with clear separation between data generation, risk scoring logic, API services, dashboard visualization, validation layers, orchestration, and testing. The pipeline can be executed end-to-end using a single command through the orchestration module, which automatically generates transaction data, performs risk scoring, and executes data quality validation checks. The project also includes automated unit tests using Pytest to validate scoring behavior and ensure consistent logic execution.

The project was built using Python 3.10 as the primary programming language along with FastAPI for backend APIs, Streamlit for frontend dashboards, Pandas for data processing, Pydantic for API validation, and Pytest for unit testing. Git and GitHub were used for version control and project management.

Project workflow:

Synthetic Transaction Generation  
↓  
Risk Scoring Engine  
↓  
Data Quality Validation  
↓  
FastAPI Risk API  
↓  
Reviewer Dashboard  

Core capabilities implemented in the project include:
- Synthetic invoice and transaction data generation
- Fraud-pattern injection logic
- Rule-based risk scoring
- Risk explanation generation
- Data quality validation framework
- FastAPI backend API service
- Streamlit reviewer dashboard
- Modular orchestration pipeline
- Automated unit testing
- Reproducible project structure

Example risk indicators used in scoring:
- High invoice amounts
- Fraud-pattern matches
- Manual review triggers
- Region-based risk sensitivity

Example generated outputs:
- Transaction risk score
- Risk level classification
- Reviewer explanation
- Data quality report
- Risk-scored transaction dataset

Project structure:

api/ → FastAPI backend service  
app/ → Streamlit dashboard  
src/ → pipeline orchestration and business logic  
tests/ → automated unit tests  
data/ → generated datasets and outputs  
----------------------------------------
How to run the project:

Install dependencies:

bash
pip install -r requirements.txt

Run full pipeline:

python -m src.pipeline

Run Streamlit dashboard:

streamlit run app/dashboard.py

Run FastAPI backend:

uvicorn api.main:app --reload

Run unit tests:

set PYTHONPATH=%cd%
pytest

The project focuses heavily on practical engineering workflows including modular backend design, API-based scoring systems, validation pipelines, reviewer workflow simulation, reproducible execution patterns, testing strategies, and clean project organization. It also demonstrates handling of real-world engineering challenges such as dependency management, local environment setup, API orchestration, modular code structuring, validation logic, and frontend-backend integration.

Future improvements planned for the platform include machine learning-based anomaly detection, OCR-based invoice extraction, LLM-generated investigation summaries, Docker containerization, CI/CD automation, drift monitoring, cloud deployment, and scalable data storage integration.

Author:
Rithik V
Senior Software Engineer | Data Engineering
