
import random
import shutil
from pathlib import Path

source_dir = Path("data/raw/skin")
output_dir = Path("data/processed/skin_split")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
random.seed(123)

if not source_dir.exists():
    raise FileNotFoundError(f"Dataset not found: {source_dir}")

if output_dir.exists():
    raise FileExistsError(
        "Output folder already exists. Please check it first."
    )

classes = sorted(
    folder for folder in source_dir.iterdir()
    if folder.is_dir()
)

for class_folder in classes:
    images = [
        file for file in class_folder.rglob("*")
        if file.is_file()
        and file.suffix.lower() in extensions
    ]

    random.shuffle(images)

    train_end = int(len(images) * 0.8)
    val_end = train_end + int(len(images) * 0.1)

    splits = {
        "train": images[:train_end],
        "validation": images[train_end:val_end],
        "test": images[val_end:]
    }

    for split_name, split_images in splits.items():
        destination = (
            output_dir / split_name / class_folder.name
        )
        destination.mkdir(parents=True, exist_ok=True)

        for index, image in enumerate(split_images):
            shutil.copy2(
                image,
                destination / f"{index}_{image.name}"
            )

        print(
            f"{class_folder.name} - {split_name}: "
            f"{len(split_images)} images"
        )

print("\nDataset splitting completed successfully!")
print(f"Output folder: {output_dir}")
