
import tensorflow as tf

base_dir = "data/processed/skin_split"
image_size = (224, 224)
batch_size = 32

train_ds = tf.keras.utils.image_dataset_from_directory(
    f"{base_dir}/train",
    image_size=image_size,
    batch_size=batch_size,
    shuffle=True,
    seed=123
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    f"{base_dir}/validation",
    image_size=image_size,
    batch_size=batch_size,
    shuffle=False
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    f"{base_dir}/test",
    image_size=image_size,
    batch_size=batch_size,
    shuffle=False
)

print("\nDatasets loaded successfully!")
print("Classes:", train_ds.class_names)
print("Training batches:", len(train_ds))
print("Validation batches:", len(val_ds))
print("Testing batches:", len(test_ds))
