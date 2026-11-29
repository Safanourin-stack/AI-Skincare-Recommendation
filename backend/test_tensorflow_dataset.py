import tensorflow as tf

dataset_path = "data/raw/skin"

dataset = tf.keras.utils.image_dataset_from_directory(
    dataset_path,
    image_size=(224, 224),
    batch_size=32,
    shuffle=True
)

print("\nDataset loaded successfully!")
print("Classes:", dataset.class_names)

for images, labels in dataset.take(1):
    print("Image batch shape:", images.shape)
    print("Label batch shape:", labels.shape)