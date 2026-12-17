> 📊 **For presentation format, please [click here](presentation.pdf).**

# 🌷 FloraVision

**Classify photos of roses, sunflowers and tulips with transfer learning, from only 100 training photos per flower.**

FloraVision reuses a pretrained **MobileNetV2** as a frozen feature extractor and trains a small classifier on top. It compares three models (a dense head, a dense head with data augmentation, and a Hyperband-tuned model), studies where the chosen model fails, and ships it in a **Streamlit** app.

![Python](https://img.shields.io/badge/python-3.13-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow%20%2F%20Keras-2.21%20%2F%203.15-orange)
![Streamlit](https://img.shields.io/badge/app-Streamlit-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## The problem

A garden shop sends customers a care guide for the flower they own. Customers upload a photo, and today a staff member picks the matching guide by hand. FloraVision picks it automatically for the three most common flowers. A wrong answer sends the wrong care guide, so besides the accuracy the project looks at **which photos** the model gets wrong and **how sure** it is about them.

## Results

| Model | Trained parameters | Validation accuracy (60 photos) | Test accuracy (30 photos) |
| :-- | --: | --: | --: |
| **Dense head** (chosen) | 3,843 | **86.7 %** | **93.3 %** |
| Hyperband-tuned | 3,843 | 86.7 % | 93.3 % |
| Dense head + augmentation | 3,843 | 75.0 % | 90.0 % |

The model was chosen by validation accuracy alone, before the test photos were opened. The dense head and the tuned model tie, so the simpler dense head is chosen.

<p align="center">
  <img src="reports/figures/confusion_matrix.png" width="38%" alt="Confusion matrix of the dense head on the 30 test photos">
  <img src="reports/figures/misclassified.png" width="58%" alt="The two misclassified test photos">
</p>

- **28 of 30 test photos are correct.** All roses and tulips are recognised. Both errors are sunflowers in cluttered scenes: among other flowers in vases, and small in a misty garden.
- **The model is unsure about its mistakes:** about 68 % confidence on both errors, against a median of 90 % on correct predictions. A confidence threshold could route doubtful photos to a staff member.
- **Augmentation and tuning did not help here.** With 60 validation photos, one photo is worth 1.7 points, so small differences between settings cannot be separated from chance.

## How it works

```
photo (any size) ─► resize to 160×160 ─► Rescaling to −1…1 ─► MobileNetV2 (frozen, ImageNet) ─► dense softmax layer ─► rose / sunflower / tulip
                                                              2,257,984 parameters, not trained    3,843 parameters, trained
```

1. **Feature extraction.** The frozen MobileNetV2 turns every photo into 1,280 numbers once, and a softmax layer (dropout 0.2, L2 0.1) is trained on them for 30 epochs.
2. **Ready for raw photos.** After training, the head is wrapped behind a `Rescaling` layer and the frozen base, so the saved model takes raw photos (pixel values 0 to 255) and does its own preprocessing. A unit test checks that the wrapped model predicts the same as the head on the features.
3. **Model selection** on the validation photos, then a single evaluation on the locked test photos.

## Project structure

```
FloraVision/
├── app/
│   └── streamlit_app.py      # upload a photo, get the flower and the probabilities
├── data/                     # 390 photos: train/ validation/ test/, one folder per flower (CC BY 2.0)
├── models/
│   └── dense_head.keras      # the chosen model; the others are rebuilt with `floravision-train`
├── notebooks/                # the analysis, step by step
│   ├── 01_data_exploration.ipynb
│   ├── 02_transfer_learning.ipynb
│   ├── 03_hyperband_tuning.ipynb
│   └── 04_test_evaluation.ipynb
├── presentation/
│   └── presentation.md       # Marp slide deck
├── reports/
│   ├── figures/              # every chart of the notebooks, used by the README and the slides
│   ├── metrics.csv           # validation and test accuracy of every model
│   └── history_*.csv         # learning curves
├── src/floravision/          # the reusable code
│   ├── config.py             # paths, image size, seeds, model settings (.env overrides)
│   ├── data.py               # loading the photos
│   ├── models.py             # MobileNetV2 base, dense head, end-to-end classifier
│   ├── train.py              # `floravision-train`: trains and saves all three models
│   ├── evaluate.py           # `floravision-evaluate`: scores all saved models
│   └── plots.py              # charts for the notebooks and the slides
├── tests/                    # pytest: data loading and model architecture
├── .env.example              # optional settings, copy to .env
└── pyproject.toml            # dependencies and tools, managed with uv
```

## Quickstart

Requirements: Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/khaldounalhanawi/FloraVision.git
cd FloraVision
uv sync                      # create .venv and install everything from uv.lock
cp .env.example .env         # optional: change folders or the default model of the app
```

**Run the app** with the included model:

```bash
uv run streamlit run app/streamlit_app.py
```

**Reproduce the results:**

```bash
uv run floravision-train     # train the three models (about 2 minutes on a laptop CPU)
uv run floravision-evaluate  # score them on the validation and test photos -> reports/metrics.csv
```

The notebooks run the same code step by step, with plots and explanations. The Hyperband search in notebook 3 takes about 12 minutes on a laptop CPU.

**Develop:**

```bash
uv run pytest                # tests
uv run ruff check .          # lint
uv run ruff format .         # format
```

## Configuration

All settings are optional; see [`.env.example`](.env.example).

| Variable | Default | Meaning |
| :-- | :-- | :-- |
| `FLORAVISION_DATA_DIR` | `data` | folder with the `train/`, `validation/` and `test/` photos |
| `FLORAVISION_MODELS_DIR` | `models` | where models are saved and where the app looks for them |
| `FLORAVISION_DEFAULT_MODEL` | `dense_head.keras` | model the app selects when it starts |

Relative paths count from the project folder.

## Limitations

- **Small evaluation sets:** 30 test photos, so one photo changes the test accuracy by 3.3 points.
- **Three flowers only:** any other flower still gets one of the three labels.
- **Cluttered scenes are the weak spot:** photos in which the flower is not the main subject.

**Next steps:** ask users to photograph one flower close up, route low-confidence predictions to staff, collect more and more varied photos, add an "other flower" class, and fine-tune the top layers of MobileNetV2 once there is enough data.

## Data and licence

The photos come from the [TensorFlow flower photos](https://www.tensorflow.org/datasets/catalog/tf_flowers) collection, taken from Flickr and licensed under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/); every photographer is credited in [`data/LICENSE.txt`](data/LICENSE.txt). The code is released under the [MIT licence](LICENSE).

## Author

**Khaldoun Alhanawi**: built as the week 5 project of the [neuefische](https://www.neuefische.de/) AI & Machine Learning Engineering.
