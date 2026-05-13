from src.data_generator import save_data
from src.risk_engine import score_transactions
from src.data_quality import run_quality_checks


def run_pipeline():
    print("\nStarting AuditIQ Pipeline...\n")

    print("Step 1: Generating synthetic transaction data...")
    save_data()

    print("\nStep 2: Running risk scoring engine...")
    score_transactions()

    print("\nStep 3: Running data quality checks...")
    run_quality_checks()

    print("\nAuditIQ pipeline completed successfully.\n")
    print("Generated files:")
    print("- data/transactions.csv")
    print("- data/risk_scored_transactions.csv")
    print("- data/data_quality_report.csv")


if __name__ == "__main__":
    run_pipeline()