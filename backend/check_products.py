
import pandas as pd

file_path = "data/raw/skincare_products_clean.csv"

df = pd.read_csv(file_path)

print("PRODUCT DATASET CHECK")
print("=" * 40)

print("Total products:", len(df))

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nProduct types:")
print(df["product_type"].value_counts())

print("\nFirst 5 products:")
print(df[["product_name", "product_type", "price"]].head())
