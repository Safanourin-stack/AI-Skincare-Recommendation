
import pandas as pd
from pathlib import Path

# Existing dataset and output locations
input_file = Path("data/raw/skincare_products_clean.csv")
output_file = Path("data/products/skincare_products_inr.csv")

# Fixed exchange rate for this project
GBP_TO_INR = 126.62

# Read the original dataset
df = pd.read_csv(input_file)

# Convert prices from pounds to rupees
gbp_prices = pd.to_numeric(
    df["price"].astype(str).str.replace("£", "", regex=False).str.strip(),
    errors="coerce"
)

df["price"] = (gbp_prices * GBP_TO_INR).round(2)
df["currency"] = "INR"

# Save separately to preserve the original CSV
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("Price conversion completed!")
print("Total products:", len(df))
print("Exchange rate: £1 = ₹126.62")
print("Converted dataset saved to:", output_file)
print(df[["product_name", "price", "currency"]].head())
