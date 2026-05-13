import pandas as pd


REQUIRED_COLUMNS = [
    "transaction_id",
    "vendor",
    "amount",
    "region",
    "transaction_date",
    "fraud_flag",
    "review_flag",
]


def run_quality_checks(input_path="data/transactions.csv", output_path="data/data_quality_report.csv"):
    df = pd.read_csv(input_path)

    checks = []

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    checks.append({
        "check_name": "required_columns_present",
        "status": "PASS" if not missing_columns else "FAIL",
        "details": "All required columns present" if not missing_columns else f"Missing columns: {missing_columns}",
    })

    null_count = int(df.isnull().sum().sum())
    checks.append({
        "check_name": "null_value_check",
        "status": "PASS" if null_count == 0 else "FAIL",
        "details": f"Total null values: {null_count}",
    })

    duplicate_count = int(df["transaction_id"].duplicated().sum())
    checks.append({
        "check_name": "duplicate_transaction_id_check",
        "status": "PASS" if duplicate_count == 0 else "FAIL",
        "details": f"Duplicate transaction IDs: {duplicate_count}",
    })

    invalid_amount_count = int((df["amount"] <= 0).sum())
    checks.append({
        "check_name": "positive_amount_check",
        "status": "PASS" if invalid_amount_count == 0 else "FAIL",
        "details": f"Invalid amount rows: {invalid_amount_count}",
    })

    valid_regions = {"US", "EU", "APAC"}
    invalid_region_count = int((~df["region"].isin(valid_regions)).sum())
    checks.append({
        "check_name": "valid_region_check",
        "status": "PASS" if invalid_region_count == 0 else "FAIL",
        "details": f"Invalid region rows: {invalid_region_count}",
    })

    report = pd.DataFrame(checks)
    report.to_csv(output_path, index=False)

    print(f"Data quality report written to {output_path}")
    print(report)

    return report


if __name__ == "__main__":
    run_quality_checks()