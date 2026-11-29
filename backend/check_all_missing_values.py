
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

csv_files = [
    PROJECT_ROOT / "data" / "raw" / "skincare_products_clean.csv",
    PROJECT_ROOT / "data" / "raw" / "ingredient-flags.csv",
    PROJECT_ROOT / "data" / "raw" / "interactions.csv",
    PROJECT_ROOT / "data" / "products" / "skincare_products_inr.csv",
]

for file_path in csv_files:
    print("\n" + "=" * 50)
    print("Dataset:", file_path.name)

    if not file_path.exists():
        print("File not found:", file_path)
        continue

    try:
        df = pd.read_csv(file_path)

        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("\nMissing values per column:")
        print(df.isnull().sum().to_string())

        total_missing = int(df.isnull().sum().sum())
        print("\nTotal missing values:", total_missing)

    except Exception as error:
        print("Error:", error)
