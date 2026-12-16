import keras
import numpy as np
import pytest
from keras.applications import mobilenet_v2

from floravision.config import CLASSES, IMAGE_SIZE
from floravision.models import build_base, build_classifier, build_dense_head, wrap_head


@pytest.fixture(scope="module")
def base() -> keras.Model:
    keras.utils.set_random_seed(0)
    return build_base(weights=None)  # random weights: no download needed, the architecture is the same


@pytest.fixture
def photos() -> np.ndarray:
    rng = np.random.default_rng(0)
    return rng.uniform(0, 255, size=(4, *IMAGE_SIZE, 3)).astype("float32")


def test_base_is_frozen(base):
    assert not base.trainable
    assert base.trainable_weights == []


def test_wrapped_head_matches_head_on_features(base, photos):
    head = build_dense_head(base.output_shape[-1])
    features = base.predict(mobilenet_v2.preprocess_input(photos.copy()), verbose=0)
    expected = head.predict(features, verbose=0)
    wrapped = wrap_head(base, head).predict(photos, verbose=0)
    np.testing.assert_allclose(wrapped, expected, atol=1e-5)


@pytest.mark.parametrize("augment", [False, True])
def test_classifier_outputs_one_probability_per_flower(base, photos, augment):
    model = build_classifier(base, dropout=0.2, l2=0.0, learning_rate=1e-3, augment=augment)
    probabilities = model.predict(photos, verbose=0)
    assert probabilities.shape == (len(photos), len(CLASSES))
    np.testing.assert_allclose(probabilities.sum(axis=1), 1.0, atol=1e-5)
