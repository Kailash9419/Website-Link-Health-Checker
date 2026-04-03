import pandas as pd
import os
from datetime import datetime


def save_report(data):
    os.makedirs("reports", exist_ok=True)

    df = pd.DataFrame(data)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = f"reports/report_{timestamp}.csv"

    df.to_csv(file_path, index=False)

    print(f"\n📁 Report saved: {file_path}")

    # Summary
    total = len(df)
    broken = len(df[df["status"] != 200])

    print("\n📊 SUMMARY")
    print(f"Total Links: {total}")
    print(f"Broken Links: {broken}")