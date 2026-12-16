import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def resolve_path(env_name: str, default: str) -> Path:
    """Read a folder from the environment; relative paths count from the project root, not the cwd."""
    path = Path(os.getenv(env_name, default))
    return path if path.is_absolute() else PROJECT_ROOT / path


DATA_DIR = resolve_path("FLORAVISION_DATA_DIR", "data")
MODELS_DIR = resolve_path("FLORAVISION_MODELS_DIR", "models")
DEFAULT_MODEL = os.getenv("FLORAVISION_DEFAULT_MODEL", "dense_head.keras")
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

CLASSES = ["rose", "sunflower", "tulip"]  # the folder names, in alphabetical order
IMAGE_SIZE = (160, 160)
BATCH_SIZE = 32
SEED = 42
EPOCHS = 30

# Settings of the two end-to-end models; the dense head is configured in models.build_dense_head
AUGMENTED_SETTINGS = {"dropout": 0.2, "l2": 0.0, "learning_rate": 1e-4, "augment": True}
TUNED_SETTINGS = {"dropout": 0.4, "l2": 0.0, "learning_rate": 1e-3, "augment": False}  # found by Hyperband

MODEL_FILES = {
    "Dense head": "dense_head.keras",
    "Dense head + augmentation": "augmented_model.keras",
    "Hyperband-tuned": "tuned_model.keras",
}
