import pandas as pd
from src.risk_engine import calculate_risk_score


def test_high_risk_transaction():
    row = pd.Series({
        "amount": 4700,
        "fraud_flag": 1,
        "review_flag": 1,
        "region": "APAC"
    })

    result = calculate_risk_score(row)

    assert result["risk_level"] == "High"
    assert result["risk_score"] >= 70


def test_low_risk_transaction():
    row = pd.Series({
        "amount": 100,
        "fraud_flag": 0,
        "review_flag": 0,
        "region": "US"
    })

    result = calculate_risk_score(row)

    assert result["risk_level"] == "Low"
    assert result["risk_score"] == 0