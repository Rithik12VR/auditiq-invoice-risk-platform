import pandas as pd


def calculate_risk_score(row):
    score = 0
    reasons = []

    if row["amount"] > 4000:
        score += 40
        reasons.append("High invoice amount")

    if row["fraud_flag"] == 1:
        score += 30
        reasons.append("Matched synthetic fraud pattern")

    if row["review_flag"] == 1:
        score += 15
        reasons.append("Marked for manual review")

    if row["region"] == "APAC":
        score += 10
        reasons.append("Higher regional review sensitivity")

    if score >= 70:
        risk_level = "High"
    elif score >= 40:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return pd.Series({
        "risk_score": min(score, 100),
        "risk_level": risk_level,
        "risk_reasons": "; ".join(reasons) if reasons else "No major risk indicators"
    })


def score_transactions(input_path="data/transactions.csv", output_path="data/risk_scored_transactions.csv"):
    df = pd.read_csv(input_path)

    risk_results = df.apply(calculate_risk_score, axis=1)
    scored_df = pd.concat([df, risk_results], axis=1)

    scored_df.to_csv(output_path, index=False)

    print(f"Risk scored data written to {output_path}")
    print(scored_df[["transaction_id", "vendor", "amount", "risk_score", "risk_level", "risk_reasons"]].head(10))

    return scored_df


if __name__ == "__main__":
    score_transactions()