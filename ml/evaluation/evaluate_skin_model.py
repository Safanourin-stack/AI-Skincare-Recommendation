import tensorflow as tf
import numpy as np
from pathlib import Path
from sklearn.metrics import (
    classification_report,
    confusion_matrix
)

model = tf.keras.models.load_model(
    "ml/models/skin_concern_model.keras"
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    "data/processed/skin_split/test",
    image_size=(224, 224),
    batch_size=32,
    shuffle=False
)

class_names = test_ds.class_names

# Apply the same normalization used during training
test_ds = test_ds.map(
    lambda images, labels: (images / 255.0, labels)
)

true_labels = np.concatenate(
    [labels.numpy() for _, labels in test_ds]
)

probabilities = model.predict(test_ds)
predicted_labels = np.argmax(probabilities, axis=1)

# ---- Test loss ----
loss_fn = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=False)
test_loss = loss_fn(true_labels, probabilities).numpy()

print("\nTest Results")
print(f"Test loss: {test_loss:.4f}")
print(f"Test accuracy: {np.mean(predicted_labels == true_labels):.4f}")

print("\nClassification Report:")
print(classification_report(
    true_labels,
    predicted_labels,
    target_names=class_names,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(true_labels, predicted_labels))