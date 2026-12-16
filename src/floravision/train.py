import keras
import pandas as pd
import tensorflow as tf

from floravision.config import AUGMENTED_SETTINGS, EPOCHS, MODELS_DIR, REPORTS_DIR, SEED, TUNED_SETTINGS
from floravision.data import load_images
from floravision.models import build_base, build_classifier, build_dense_head, extract_features, wrap_head


def train_dense_head(
    train_ds: tf.data.Dataset, valid_ds: tf.data.Dataset
) -> tuple[keras.Model, pd.DataFrame]:
    """Train a dense head on frozen MobileNetV2 features; return it wrapped to accept raw photos."""
    base = build_base()
    x_train, y_train = extract_features(base, train_ds)
    x_valid, y_valid = extract_features(base, valid_ds)
    keras.utils.clear_session()
    keras.utils.set_random_seed(SEED)  # seeded right before the head, so its start weights are reproducible
    head = build_dense_head(x_train.shape[1])
    history = head.fit(x_train, y_train, validation_data=(x_valid, y_valid), epochs=EPOCHS, verbose=0)
    return wrap_head(base, head), pd.DataFrame(history.history)


def train_classifier(
    train_ds: tf.data.Dataset, valid_ds: tf.data.Dataset, settings: dict
) -> tuple[keras.Model, pd.DataFrame]:
    """Train an end-to-end model on the photos with the given build_classifier settings."""
    base = build_base()
    keras.utils.clear_session()
    keras.utils.set_random_seed(SEED)
    model = build_classifier(base, **settings)
    history = model.fit(train_ds, validation_data=valid_ds, epochs=EPOCHS, verbose=0)
    return model, pd.DataFrame(history.history)


def save_run(model: keras.Model, history: pd.DataFrame, name: str) -> None:
    """Save a trained model to models/ and its learning curves to reports/."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    model.save(MODELS_DIR / f"{name}.keras")
    history.to_csv(REPORTS_DIR / f"history_{name}.csv", index_label="epoch")


def main() -> None:
    """Train the three models with the settings of the notebooks and save them."""
    valid_ds = load_images("validation")

    model, history = train_dense_head(load_images("train"), valid_ds)
    save_run(model, history, "dense_head")
    print(f"dense_head: validation accuracy {history['val_accuracy'].iloc[-1]:.3f}")

    runs = {"augmented_model": AUGMENTED_SETTINGS, "tuned_model": TUNED_SETTINGS}
    for name, settings in runs.items():
        model, history = train_classifier(load_images("train", shuffle=True), valid_ds, settings)
        save_run(model, history, name)
        print(f"{name}: validation accuracy {history['val_accuracy'].iloc[-1]:.3f}")


if __name__ == "__main__":
    main()
