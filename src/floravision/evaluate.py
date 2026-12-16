import keras
import numpy as np
import pandas as pd

from floravision.config import MODEL_FILES, MODELS_DIR, REPORTS_DIR
from floravision.data import collect_batches, load_images


def accuracy(model: keras.Model, images: np.ndarray, labels: np.ndarray) -> float:
    """Share of photos whose most probable flower is the true one; works for compiled and plain models."""
    return float((model.predict(images, verbose=0).argmax(axis=1) == labels).mean())


def score_models() -> pd.DataFrame:
    """Validation and test accuracy of every saved model, best validation accuracy first.

    Ties are broken by the order in MODEL_FILES, which lists the simplest model first.
    """
    valid_images, valid_labels = collect_batches(load_images("validation"))
    test_images, test_labels = collect_batches(load_images("test"))
    rows = []
    for label, file_name in MODEL_FILES.items():
        path = MODELS_DIR / file_name
        if not path.exists():
            print(f"skipped {label}: {path} not found, run `floravision-train` first")
            continue
        model = keras.models.load_model(path)
        rows.append(
            {
                "model": label,
                "file": file_name,
                "validation_accuracy": accuracy(model, valid_images, valid_labels),
                "test_accuracy": accuracy(model, test_images, test_labels),
            }
        )
    table = pd.DataFrame(rows).set_index("model")
    return table.sort_values("validation_accuracy", ascending=False, kind="stable")


def main() -> None:
    """Score all saved models and write the table to reports/metrics.csv."""
    table = score_models()
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    table.to_csv(REPORTS_DIR / "metrics.csv")
    print(table.round(3).to_string())
    print(f"\nchosen model (best validation accuracy): {table.index[0]}")


if __name__ == "__main__":
    main()
