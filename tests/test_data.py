from floravision.config import BATCH_SIZE, CLASSES, IMAGE_SIZE
from floravision.data import collect_batches, count_photos, load_images


def test_every_split_is_balanced():
    counts = count_photos()
    assert list(counts.index) == CLASSES
    assert counts.to_dict() == {
        "train": dict.fromkeys(CLASSES, 100),
        "validation": dict.fromkeys(CLASSES, 20),
        "test": dict.fromkeys(CLASSES, 10),
    }


def test_test_photos_load_raw_and_in_order():
    dataset = load_images("test")
    images, labels = collect_batches(dataset)
    assert images.shape == (30, *IMAGE_SIZE, 3)
    assert images.max() > 1  # raw pixel values, the models rescale them themselves
    assert list(labels) == sorted(labels)  # shuffle=False keeps the folders in class order
    assert len(dataset) == -(-30 // BATCH_SIZE)  # number of batches, rounded up
