from pathlib import Path

import keras
import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf

from floravision.config import CLASSES, DEFAULT_MODEL, MODELS_DIR


@st.cache_resource  # load each model only once, not again every time the page changes
def load_model(path: str) -> keras.Model:
    return keras.models.load_model(path)


def prepare_photo(photo_bytes: bytes, model: keras.Model) -> tf.Tensor:
    """Decode and resize a photo the same way image_dataset_from_directory loaded the training photos."""
    image = tf.io.decode_image(photo_bytes, channels=3, expand_animations=False)
    height, width = model.input_shape[1:3]
    return tf.image.resize(image, (height, width))  # bilinear, the default of image_dataset_from_directory


def choose_model() -> keras.Model | None:
    """Let the user pick one of the saved models; the default model from .env is preselected."""
    model_files = sorted(MODELS_DIR.glob("*.keras"))
    if not model_files:
        st.error(f"No model found in `{MODELS_DIR}`. Train one first with `uv run floravision-train`.")
        return None
    names = [path.name for path in model_files]
    default_index = names.index(DEFAULT_MODEL) if DEFAULT_MODEL in names else 0
    model_path = st.selectbox(
        "Model", model_files, index=default_index, format_func=lambda path: Path(path).name
    )
    return load_model(str(model_path))


def main() -> None:
    st.set_page_config(page_title="FloraVision", page_icon="🌷")
    st.title("🌷 FloraVision")
    st.write(
        "Upload a photo of a **rose**, a **sunflower** or a **tulip**, and the model tells you which it is."
    )
    st.caption(
        "The model knows only these three flowers: any other flower still gets one of the three labels."
    )

    model = choose_model()
    if model is None:
        st.stop()

    photo = st.file_uploader("Flower photo", type=["jpg", "jpeg", "png"])
    if photo is not None:
        st.image(photo, width=300)
        pixels = prepare_photo(photo.getvalue(), model)
        probabilities = model.predict(pixels[np.newaxis], verbose=0)[0]  # a batch of one photo
        st.subheader(f"Prediction: {CLASSES[probabilities.argmax()]} ({probabilities.max():.0%})")
        st.bar_chart(pd.Series(probabilities, index=CLASSES, name="probability"))


main()
