
import pandas as pd
from pathlib import Path

print("========== DATA QUALITY AUDIT ==========")

for file in Path("data").glob("*.csv"):
    df = pd.read_csv(file)

    print(f"\n--- {file.name} ---")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

print("\n========== AUDIT COMPLETE ==========")
