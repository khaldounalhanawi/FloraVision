import keras
import numpy as np
import tensorflow as tf
from keras.applications import mobilenet_v2

from floravision.config import CLASSES, IMAGE_SIZE

INPUT_SHAPE = IMAGE_SIZE + (3,)


def build_base(weights: str | None = "imagenet") -> keras.Model:
    """MobileNetV2 without its ImageNet classifier, frozen: it turns a photo into 1,280 numbers."""
    base = mobilenet_v2.MobileNetV2(
        include_top=False, weights=weights, input_shape=INPUT_SHAPE, pooling="avg"
    )
    base.trainable = False
    return base


def extract_features(base: keras.Model, dataset: tf.data.Dataset) -> tuple[np.ndarray, np.ndarray]:
    """Run the frozen base over every batch; return one feature row per photo and the labels."""
    features = []
    labels = []
    for images, label_batch in dataset:
        prepared = mobilenet_v2.preprocess_input(images)  # pixels from 0...255 to -1...1
        features.append(base.predict(prepared, verbose=0))
        labels.append(label_batch.numpy())
    return np.concatenate(features), np.concatenate(labels)


def build_dense_head(n_features: int) -> keras.Sequential:
    """A compiled softmax layer that classifies the extracted features."""
    head = keras.Sequential(
        [
            keras.Input(shape=(n_features,)),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(
                len(CLASSES), activation="softmax", kernel_regularizer=keras.regularizers.L2(0.1)
            ),
        ],
        name="dense_head",
    )
    head.compile(
        loss="sparse_categorical_crossentropy",
        optimizer=keras.optimizers.Adam(learning_rate=1e-3),
        metrics=["accuracy"],
    )
    return head


def wrap_head(base: keras.Model, head: keras.Model) -> keras.Sequential:
    """Put the rescaling and the frozen base in front of a trained head, so the model accepts raw photos.

    The Rescaling layer does exactly what mobilenet_v2.preprocess_input does, and the head keeps its
    trained weights, so the wrapped model predicts the same as the head on the extracted features.
    It is left uncompiled: it is only used for predictions, and the head keeps its own optimizer.
    """
    model = keras.Sequential(
        [keras.Input(shape=INPUT_SHAPE), keras.layers.Rescaling(scale=1 / 127.5, offset=-1), base, head],
        name="dense_head_end_to_end",
    )
    return model


def build_augmentation() -> keras.Sequential:
    """Random flips, rotations and zooms; active only during training, switched off for predictions."""
    return keras.Sequential(
        [
            keras.layers.RandomFlip("horizontal"),
            keras.layers.RandomRotation(0.1),
            keras.layers.RandomZoom(0.1),
        ],
        name="augmentation",
    )


def build_classifier(
    base: keras.Model, dropout: float, l2: float, learning_rate: float, augment: bool = False
) -> keras.Sequential:
    """A compiled end-to-end model: (augmentation) -> rescaling -> frozen base -> dropout -> softmax."""
    layers = [keras.Input(shape=INPUT_SHAPE)]
    if augment:
        layers.append(build_augmentation())
    regularizer = keras.regularizers.L2(l2) if l2 else None
    layers += [
        keras.layers.Rescaling(scale=1 / 127.5, offset=-1),
        base,
        keras.layers.Dropout(dropout),
        keras.layers.Dense(len(CLASSES), activation="softmax", kernel_regularizer=regularizer),
    ]
    model = keras.Sequential(layers)
    model.compile(
        loss="sparse_categorical_crossentropy",
        optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
        metrics=["accuracy"],
    )
    return model
