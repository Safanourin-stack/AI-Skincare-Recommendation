
import tensorflow as tf
from pathlib import Path

# Dataset settings
base_dir = Path("data/processed/skin_split")
image_size = (224, 224)
batch_size = 32

# Load datasets
train_ds = tf.keras.utils.image_dataset_from_directory(
    base_dir / "train",
    image_size=image_size,
    batch_size=batch_size,
    shuffle=True,
    seed=123
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    base_dir / "validation",
    image_size=image_size,
    batch_size=batch_size,
    shuffle=False
)

class_names = train_ds.class_names
print("Skin concern classes:", class_names)

# Normalize pixel values from 0-255 to 0-1
train_ds = train_ds.map(
    lambda images, labels: (images / 255.0, labels)
)
val_ds = val_ds.map(
    lambda images, labels: (images / 255.0, labels)
)

# Load pretrained MobileNetV2
base_model = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# Build classification model
inputs = tf.keras.Input(shape=(224, 224, 3))
x = base_model(inputs, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.3)(x)
outputs = tf.keras.layers.Dense(
    len(class_names),
    activation="softmax"
)(x)

model = tf.keras.Model(inputs, outputs)

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Train model
model.summary()

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=5
)

# Save model
Path("ml/models").mkdir(parents=True, exist_ok=True)
model.save("ml/models/skin_concern_model.keras")

print("\nTraining completed!")
print("Model saved to ml/models/skin_concern_model.keras")
