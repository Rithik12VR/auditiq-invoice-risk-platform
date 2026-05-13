import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_transactions(n=1000):
    data = []

    vendors = ["Amazon", "Walmart", "Target", "Apple", "Microsoft"]
    regions = ["US", "EU", "APAC"]

    for i in range(n):
        vendor = random.choice(vendors)

        amount = round(np.random.uniform(10, 5000), 2)

        # Fraud injection logic
        fraud_flag = 0
        if amount > 4000 or np.random.rand() < 0.05:
            fraud_flag = 1

        review_flag = 1 if fraud_flag == 1 or np.random.rand() < 0.1 else 0

        transaction_date = datetime.now() - timedelta(days=random.randint(0, 30))

        data.append({
            "transaction_id": i,
            "vendor": vendor,
            "amount": amount,
            "region": random.choice(regions),
            "transaction_date": transaction_date.strftime("%Y-%m-%d"),
            "fraud_flag": fraud_flag,
            "review_flag": review_flag
        })

    df = pd.DataFrame(data)
    return df


def save_data():
    df = generate_transactions(2000)
    df.to_csv("data/transactions.csv", index=False)
    print("Data generated at data/transactions.csv")


if __name__ == "__main__":
    save_data()