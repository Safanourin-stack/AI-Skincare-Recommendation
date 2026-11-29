
from pathlib import Path
from PIL import Image

base_dir = Path("data/processed/skin_split")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

image_formats = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".bmp": "BMP",
    ".webp": "WEBP"
}

fixed = 0
failed = []

for path in base_dir.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in extensions:
        continue

    try:
        with Image.open(path) as image:
            rgb_image = image.convert("RGB")
            temp_path = path.with_name(
                path.stem + "_rgb" + path.suffix
            )

            rgb_image.save(
                temp_path,
                format=image_formats[path.suffix.lower()]
            )

        temp_path.replace(path)
        fixed += 1

    except Exception as error:
        failed.append((str(path), str(error)))

print("Images converted to RGB:", fixed)
print("Images that failed:", len(failed))

for path, error in failed[:10]:
    print(path, error)
