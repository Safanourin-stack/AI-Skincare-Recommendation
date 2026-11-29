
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
    print("\n" + "=" * 55)
    print("Dataset:", file_path.name)

    if not file_path.exists():
        print("File not found!")
        continue

    df = pd.read_csv(file_path)

    print("Total rows:", len(df))
    print("Exact duplicate rows:", int(df.duplicated().sum()))

    if "product_name" in df.columns:
        print(
            "Duplicate product names:",
            int(df["product_name"].duplicated().sum())
        )

    if {"User_ID", "Product_ID"}.issubset(df.columns):
        print(
            "Repeated user-product pairs:",
            int(df.duplicated(
                subset=["User_ID", "Product_ID"]
            ).sum())
        )
