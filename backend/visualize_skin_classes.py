
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "data" / "raw" / "skin"

image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

class_counts = {}

for class_dir in sorted(DATASET_DIR.iterdir()):
    if not class_dir.is_dir():
        continue

    count = sum(
        1 for file in class_dir.rglob("*")
        if file.is_file()
        and file.suffix.lower() in image_extensions
    )

    class_counts[class_dir.name] = count

if not class_counts:
    raise ValueError(
        f"No class folders found in {DATASET_DIR}"
    )

print("Skin image counts:")
for class_name, count in class_counts.items():
    print(f"{class_name}: {count}")

plt.figure(figsize=(12, 6))
plt.bar(class_counts.keys(), class_counts.values())
plt.title("Distribution of Skin Concern Images")
plt.xlabel("Skin Concern")
plt.ylabel("Number of Images")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()

output_file = (
    PROJECT_ROOT / "ml" / "evaluation"
    / "skin_class_distribution.png"
)
output_file.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(output_file, dpi=300, bbox_inches="tight")
plt.show()

print("\nGraph saved to:", output_file)
