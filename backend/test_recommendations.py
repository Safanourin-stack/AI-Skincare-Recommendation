
from backend.services.recommendation_service import (
    recommend_products
)

products = recommend_products("dark spots", limit=5)

print("Recommendations for dark spots")
print("Number of matching products:", len(products))

for product in products:
    print("-" * 40)
    print("Name:", product["product_name"])
    print("Type:", product["product_type"])
    print("Price: ₹", product["price"])
    print("Ingredients:", product["matched_ingredients"])
