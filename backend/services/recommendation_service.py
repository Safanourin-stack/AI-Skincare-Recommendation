
import ast
import re
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dataset paths
PRODUCT_FILE = (
    PROJECT_ROOT / "data" / "products" / "skincare_products_inr.csv"
)

INGREDIENT_FILE = (
    PROJECT_ROOT / "data" / "raw" / "ingredient-flags.csv"
)

# Ingredient keywords associated with each predicted concern
CONCERN_RULES = {
    "dark spots": ["niacinamide", "vitamin c", "ascorbic acid"],
    "pigmentation": ["niacinamide", "vitamin c", "ascorbic acid"],
    "darkcircles": ["caffeine", "niacinamide"],
    "inflammatory acne": ["salicylic acid", "niacinamide"],
    "non inflammatory acne": ["salicylic acid", "niacinamide"],
    "redness": ["centella", "aloe"],
    "pores": ["niacinamide", "salicylic acid"],
    "wrinkles": ["retinol", "peptide", "hyaluronic acid"],
}

def normalize(value):
    """Normalize ingredient names for comparison."""
    value = str(value).lower().strip()
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return " ".join(value.split())

def parse_ingredients(value):
    """Convert the product ingredient field into a list."""
    if pd.isna(value):
        return []

    text = str(value).strip()

    try:
        parsed = ast.literal_eval(text)
        if isinstance(parsed, list):
            return [str(item).strip() for item in parsed if str(item).strip()]
    except (ValueError, SyntaxError):
        pass

    return [
        item.strip().strip("'\"[]")
        for item in text.split(",")
        if item.strip().strip("'\"[]")
    ]

def clean_value(value):
    """Convert missing pandas values into JSON-friendly values."""
    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        value = value.item()

    return value

def load_ingredient_lookup():
    """Create a lookup using INCI and display ingredient names."""

    if not INGREDIENT_FILE.exists():
        raise FileNotFoundError(
            f"Ingredient dataset not found: {INGREDIENT_FILE}"
        )

    ingredients = pd.read_csv(INGREDIENT_FILE)

    required = ["inci_name", "display_name"]

    for column in required:
        if column not in ingredients.columns:
            raise ValueError(
                f"Ingredient dataset is missing column: {column}"
            )

    lookup = {}

    for _, row in ingredients.iterrows():
        details = {
            column: clean_value(row[column])
            for column in ingredients.columns
        }

        for column in ["inci_name", "display_name"]:
            name = normalize(row[column])

            if name:
                lookup[name] = details

    return lookup

def recommend_products(concern, limit=5):
    """
    Recommend products using concern-related ingredient matches
    and ingredient information from ingredient-flags.csv.
    """

    if not PRODUCT_FILE.exists():
        raise FileNotFoundError(
            f"Product dataset not found: {PRODUCT_FILE}"
        )

    products = pd.read_csv(PRODUCT_FILE)

    required = [
        "product_name",
        "product_type",
        "clean_ingreds",
        "price",
    ]

    missing = [
        column for column in required
        if column not in products.columns
    ]

    if missing:
        raise ValueError(
            f"Product dataset is missing columns: {missing}"
        )

    concern_key = normalize(concern)
    search_terms = CONCERN_RULES.get(concern_key, [])

    if not search_terms:
        return []

    ingredient_lookup = load_ingredient_lookup()

    results = []

    for _, row in products.iterrows():

        product_ingredients = parse_ingredients(
            row["clean_ingreds"]
        )

        matched = []
        ingredient_details = []

        for ingredient in product_ingredients:
            ingredient_name = normalize(ingredient)

            if not ingredient_name:
                continue

            matching_terms = [
                term for term in search_terms
                if normalize(term) in ingredient_name
            ]

            if not matching_terms:
                continue

            if ingredient not in matched:
                matched.append(ingredient)

            details = ingredient_lookup.get(ingredient_name)

            if details is None:
                # Try matching against known INCI/display names.
                details = next(
                    (
                        item for name, item in ingredient_lookup.items()
                        if name in ingredient_name or ingredient_name in name
                    ),
                    None
                )

            if details:
                ingredient_details.append({
                    "ingredient": ingredient,
                    "function": details.get("function"),
                    "is_active": details.get("is_active"),
                    "fa_trigger": details.get("fa_trigger"),
                    "comedogenic": details.get("comedogenic"),
                    "fragrance": details.get("fragrance"),
                    "eu_allergen": details.get("eu_allergen"),
                    "alcohol_type": details.get("alcohol_type"),
                    "pregnancy_caution": details.get("pregnancy_caution"),
                })

        if not matched:
            continue

        price = pd.to_numeric(
            pd.Series([row["price"]]),
            errors="coerce"
        ).iloc[0]

        results.append({
            "product_name": str(row["product_name"]),
            "product_type": str(row["product_type"]),
            "price": None if pd.isna(price) else float(price),
            "currency": str(row.get("currency", "INR")),
            "matched_ingredients": matched,
            "ingredient_details": ingredient_details,
            "product_url": str(row.get("product_url", "")),
            "match_count": len(matched),
        })

    # Prefer products with more matching ingredients.
    # Use price as a secondary sorting criterion.
    results.sort(
        key=lambda product: (
            -product["match_count"],
            product["price"] is None,
            product["price"] if product["price"] is not None else 0
        )
    )

    for product in results:
        product.pop("match_count")

    return results[:max(0, int(limit))]