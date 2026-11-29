
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

file_path = (
    PROJECT_ROOT / "data" / "raw" / "ingredient-flags.csv"
)

df = pd.read_csv(file_path)

columns = [
    "function",
    "fa_trigger",
    "comedogenic",
    "alcohol_type",
]

for column in columns:
    print("\n" + "=" * 45)
    print("Column:", column)
    print("Data type:", df[column].dtype)
    print("Missing:", df[column].isna().sum())

    print("\nExisting values:")
    print(df[column].value_counts(dropna=False).head(15))
