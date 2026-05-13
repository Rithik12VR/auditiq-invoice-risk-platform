from fastapi import FastAPI
from pydantic import BaseModel
from src.risk_engine import calculate_risk_score

app = FastAPI(title="AuditIQ Risk API")


class InvoiceRequest(BaseModel):
    transaction_id: int
    vendor: str
    amount: float
    region: str
    fraud_flag: int = 0
    review_flag: int = 0


@app.get("/")
def health_check():
    return {"status": "ok", "service": "AuditIQ Risk API"}


@app.post("/score")
def score_invoice(invoice: InvoiceRequest):
    row = invoice.model_dump()
    risk = calculate_risk_score(row)

    return {
        "transaction_id": invoice.transaction_id,
        "vendor": invoice.vendor,
        "amount": invoice.amount,
        "region": invoice.region,
        "risk_score": int(risk["risk_score"]),
        "risk_level": risk["risk_level"],
        "risk_reasons": risk["risk_reasons"],
    }