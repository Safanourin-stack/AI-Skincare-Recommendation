import os

skin_path = "data/raw/skin"

print("\nSKIN DATASET CHECK")
print("=" * 40)

total = 0

for category in os.listdir(skin_path):
    category_path = os.path.join(skin_path, category)

    if os.path.isdir(category_path):
        count = 0

        for root, folders, files in os.walk(category_path):
            for file in files:
                if file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                    count += 1

        print(f"{category}: {count} images")
        total += count

print("=" * 40)
print(f"TOTAL IMAGES: {total}")