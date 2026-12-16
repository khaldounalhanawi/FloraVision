import math

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from sklearn.metrics import ConfusionMatrixDisplay

from floravision.config import CLASSES, DATA_DIR, FIGURES_DIR

NAVY = "#23364D"
BLUE = "#66849A"
TEAL = "#72A99A"
OCHRE = "#D6AD67"

PLOT_STYLE = {
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "axes.titlelocation": "left",
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "axes.prop_cycle": plt.cycler(color=[BLUE, NAVY, TEAL, OCHRE]),
}


def save_figure(fig: Figure, name: str) -> None:
    """Save a figure as reports/figures/<name>.png for the README and the presentation."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES_DIR / f"{name}.png", dpi=150, bbox_inches="tight")


def show_photo_grid(n_per_class: int = 5) -> Figure:
    """The first training photos of every flower, one row per flower, with their size in pixels."""
    fig, axes = plt.subplots(len(CLASSES), n_per_class, figsize=(3 * n_per_class, 9))
    for row, flower in enumerate(CLASSES):
        files = sorted((DATA_DIR / "train" / flower).glob("*.jpg"))[:n_per_class]
        for col, file in enumerate(files):
            photo = plt.imread(file)
            axes[row, col].imshow(photo)
            axes[row, col].set_title(f"{flower}\n{photo.shape[1]} x {photo.shape[0]}", fontsize=11)
            axes[row, col].axis("off")
    fig.tight_layout()
    return fig


def plot_curves(history: pd.DataFrame, title: str) -> Figure:
    """Training and validation loss and accuracy per epoch of one training run."""
    fig, (ax_loss, ax_acc) = plt.subplots(1, 2, figsize=(12, 4))
    epochs = history.index + 1
    for ax, metric in [(ax_loss, "loss"), (ax_acc, "accuracy")]:
        ax.plot(epochs, history[metric], label="training", lw=2)
        ax.plot(epochs, history[f"val_{metric}"], label="validation", lw=2.5)
        ax.set_title(f"{title}: {metric}")
        ax.set_xlabel("epoch")
        ax.legend()
    fig.tight_layout()
    return fig


def plot_accuracy_comparison(scores: pd.DataFrame) -> Figure:
    """Grouped bars of the validation and test accuracy of every model."""
    fig, ax = plt.subplots(figsize=(10, 4.5))
    columns = {"validation_accuracy": "validation (60 photos)", "test_accuracy": "test (30 photos)"}
    scores[list(columns)].rename(columns=columns).plot.bar(ax=ax, rot=0, width=0.7, color=[BLUE, TEAL])
    for container in ax.containers:
        ax.bar_label(container, fmt=lambda value: f"{value:.0%}", padding=3, color=NAVY)
    ax.set_ylim(0, 1.2)
    ax.set_xlabel("")
    ax.set_ylabel("accuracy")
    ax.grid(axis="x", visible=False)
    ax.set_title("Validation and test accuracy per model")
    ax.legend(loc="upper left", ncols=2)
    return fig


def plot_confusion(y_true: np.ndarray, y_pred: np.ndarray, title: str) -> Figure:
    """Confusion matrix of true (rows) against predicted (columns) flowers."""
    fig, ax = plt.subplots(figsize=(6, 5))
    ConfusionMatrixDisplay.from_predictions(
        y_true,
        y_pred,
        labels=range(len(CLASSES)),
        display_labels=CLASSES,
        cmap="Blues",
        colorbar=False,
        ax=ax,
    )
    ax.grid(False)
    ax.set_title(title)
    return fig


def show_misclassified(images: np.ndarray, y_true: np.ndarray, probabilities: np.ndarray) -> Figure:
    """Every wrongly classified photo with its true label, predicted label and confidence."""
    y_pred = probabilities.argmax(axis=1)
    wrong = np.flatnonzero(y_true != y_pred)
    n_cols = min(4, max(len(wrong), 1))
    n_rows = max(math.ceil(len(wrong) / n_cols), 1)
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(4 * n_cols, 4.2 * n_rows), squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for ax, index in zip(axes.flat, wrong, strict=False):
        ax.imshow(images[index].astype("uint8"))
        ax.set_title(
            f"true: {CLASSES[y_true[index]]}\n"
            f"predicted: {CLASSES[y_pred[index]]} ({probabilities[index].max():.0%})",
            color="firebrick",
            fontsize=12,
        )
    if len(wrong) == 0:
        axes[0, 0].set_title("no misclassified photos")
    fig.tight_layout()
    return fig
