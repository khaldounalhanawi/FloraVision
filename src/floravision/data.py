import keras
import numpy as np
import pandas as pd
import tensorflow as tf

from floravision.config import BATCH_SIZE, CLASSES, DATA_DIR, IMAGE_SIZE, SEED

SPLITS = ["train", "validation", "test"]


def load_images(split: str, shuffle: bool = False) -> tf.data.Dataset:
    """Batches of raw photos (pixel values 0 to 255, resized to IMAGE_SIZE) and integer labels."""
    return keras.utils.image_dataset_from_directory(
        DATA_DIR / split,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="int",
        class_names=CLASSES,
        shuffle=shuffle,
        seed=SEED,
        verbose=False,
    )


def count_photos() -> pd.DataFrame:
    """Number of photos per flower (rows) and split (columns)."""
    counts = {}
    for split in SPLITS:
        counts[split] = {flower: len(list((DATA_DIR / split / flower).glob("*.jpg"))) for flower in CLASSES}
    return pd.DataFrame(counts)


def collect_batches(dataset: tf.data.Dataset) -> tuple[np.ndarray, np.ndarray]:
    """Stack all batches of a dataset into one array of photos and one array of labels."""
    images = []
    labels = []
    for image_batch, label_batch in dataset:
        images.append(image_batch.numpy())
        labels.append(label_batch.numpy())
    return np.concatenate(images), np.concatenate(labels)
