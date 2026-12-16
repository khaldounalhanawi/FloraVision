---
marp: true
theme: default
paginate: true
size: 16:9
title: FloraVision
author: Khaldoun Alhanawi
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
  section {
    font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
    background: #F7F8F6;
    color: #252B32;
    font-size: 26px;
    padding: 56px 64px;
  }
  h1, h2 { color: #23364D; font-weight: 700; letter-spacing: -0.01em; }
  h2 { font-size: 1.45em; margin-bottom: 0.6em; }
  h2::after { content: ""; display: block; width: 48px; height: 4px; background: #72A99A; margin-top: 0.35em; }
  strong { color: #23364D; }
  em { color: #66849A; font-style: normal; }
  table { font-size: 0.85em; border-collapse: collapse; }
  th { background: #23364D; color: #F7F8F6; }
  td, th { padding: 0.35em 0.8em; }
  code { background: #E6EAE8; color: #23364D; border-radius: 4px; }
  pre { background: #23364D; border-radius: 6px; font-size: 0.68em; }
  pre code { background: transparent; color: #F7F8F6; }
  blockquote { border-left: 6px solid #D6AD67; background: #FFFFFF; padding: 0.5em 1em; color: #252B32; font-size: 0.9em; }
  footer { color: #78828C; font-size: 0.55em; }
  section::after { color: #78828C; font-size: 0.6em; }
  section.lead { background: #23364D; color: #F7F8F6; justify-content: center; }
  section.lead h1 { color: #F7F8F6; font-size: 2.3em; margin-bottom: 0.1em; }
  section.lead h2 { color: #D6AD67; font-weight: 600; font-size: 1.2em; }
  section.lead h2::after { background: #72A99A; }
  section.lead p, section.lead strong { color: #D9DDDC; }
  section.small { font-size: 22px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# 🌷 FloraVision

## Teaching a model to tell roses, sunflowers and tulips apart, from 100 photos each

**Khaldoun Alhanawi** · neuefische AI & Machine Learning Engineering bootcamp

---

## A wrong flower means a wrong care guide

**The situation**

- Customers upload a photo of their flower and receive a **care guide**
- Today a staff member picks the guide **by hand**
- Goal: pick it **automatically** for roses, sunflowers and tulips

**The questions**

- Given a photo, **which of the three flowers** is it?
- **When can we trust** the answer, and when should a person check it?

---

<!-- _class: small -->

![bg right:45% fit](../reports/figures/sample_photos.png)

## 300 photos to learn from, and they are messy

| Split | Per flower | Total | Used for |
| :-- | --: | --: | :-- |
| Train | 100 | 300 | fitting |
| Validation | 20 | 60 | choosing |
| **Test** | **10** | **30** | **final check** |

- Close-ups, fields, bouquets, market stalls
- Roses and tulips share colours: **shape** matters
- One test photo = **3.3 points** of accuracy

*TensorFlow flower photos, Flickr, CC BY 2.0*

---

## Off the shelf, MobileNetV2 does not know our flowers

![w:1100](../reports/figures/imagenet_top_labels.png)

ImageNet has no rose, sunflower or tulip class. The network names **things in the scene**: vases, bees, fences. Only sunflowers get a consistent label: *daisy*, for 53 of 100 photos.

> But its **features**, 1,280 numbers per photo that describe shapes, textures and colours, can be reused.

---

## Transfer learning: freeze the network, train one layer

```
photo ─► resize 160×160 ─► rescale to −1…1 ─► MobileNetV2, frozen ─► softmax layer ─► rose / sunflower / tulip
                                              2,257,984 parameters      3,843 parameters
                                              pretrained on ImageNet    trained on our photos
```

| Model | What changes |
| :-- | :-- |
| **1 · Dense head** | features extracted once, softmax layer with dropout 0.2 and L2 0.1 |
| **2 · + augmentation** | photos randomly flipped, rotated and zoomed in every epoch |
| **3 · Hyperband-tuned** | dropout, L2 and learning rate chosen from 81 tried settings |

---

## The dense head learns fast and levels off at 86.7 %

![w:1120](../reports/figures/curves_dense_head.png)

**Observed:** training accuracy reaches 100 %, validation stays at **52 of 60 photos** from epoch 17 on.
**Interpretation:** it overfits a little, as expected with 100 photos per flower, but the validation loss keeps falling.

---

## Augmentation closes the gap, but only reaches 75 %

![w:1120](../reports/figures/curves_augmented.png)

**Observed:** training and validation stay close, and both are still rising after 30 epochs.
**Interpretation:** the randomly changed photos make learning slower; more epochs might help. *Not tested.*

---

## Hyperband finds 90 % in a short run, but it does not hold

![w:1120](../reports/figures/curves_tuned.png)

- Best of **81 settings**: dropout 0.4, no L2, learning rate 1e-3, with **90 %** after 4 epochs
- Retrained for 30 epochs: **86.7 %**, a tie with the dense head
- The validation loss rises after epoch 5: the model overfits, and the 90 % was partly luck on 60 photos

---

![bg right:50% fit](../reports/figures/accuracy_comparison.png)

## The simplest model wins: 28 of 30 test photos

| Model | Validation | Test |
| :-- | --: | --: |
| **Dense head** | **86.7 %** | **93.3 %** |
| Hyperband-tuned | 86.7 % | 93.3 % |
| + augmentation | 75.0 % | 90.0 % |

- Chosen **by validation only**, before opening the test set
- Tie broken in favour of the simpler model
- Validation was a fair, slightly cautious estimate of the test result

---

![bg left:34% fit](../reports/figures/confusion_matrix.png)

## Both errors are sunflowers that are not the main subject

![w:640](../reports/figures/misclassified.png)

- All **roses** and **tulips** correct; **8 of 10 sunflowers**
- Sunflowers among other flowers in vases → *tulip*
- Small sunflowers in a misty garden → *rose*
- Two errors are a **hint, not a proven pattern**

---

## The model knows when it is unsure

| Test predictions | Photos | Lowest confidence | Median | Highest |
| :-- | --: | --: | --: | --: |
| correct | 28 | 55 % | 90 % | 100 % |
| **wrong** | **2** | **67 %** | **68 %** | **69 %** |

A threshold of **70 %** sends **6 of 30** photos to a staff member, including **both errors**: no wrong care guide goes out automatically, at the cost of 4 correct photos checked by hand.

> With 30 photos the threshold cannot be set reliably yet, but the direction is clear: **low confidence = ask a person.**

---

<!-- _class: small -->

## From notebook to product

**The engineering fix:** a head trained on features cannot read a photo. FloraVision saves it as **one model that takes raw photos**: `Rescaling` → frozen base → trained head. Same weights, same predictions (checked by a unit test), and it works directly in the app.

| | |
| :-- | :-- |
| **Package** | `src/floravision`: config, data, models, training, evaluation, plots |
| **Reproducible** | fixed seeds, `uv.lock`, `floravision-train` and `floravision-evaluate` commands |
| **Analysis** | four notebooks, from exploration to test evaluation, every chart saved to `reports/` |
| **Quality** | pytest, ruff, GitHub Actions CI |
| **App** | Streamlit: upload a photo, see the flower and the probabilities |

---

## Conclusion and next steps

**What we found**

- A frozen MobileNetV2 and **3,843 trained parameters** classify **93 %** of new photos correctly
- Augmentation and tuning did **not** beat the plain dense head on this small data set
- The weak spot: **cluttered photos** in which the flower is not the main subject

**What to do next**

1. Ask customers for **one flower, close up**, and show the three covered flowers
2. Send **low-confidence** photos to a staff member
3. Collect more varied photos and add an **"other flower"** class
4. **Fine-tune** the top MobileNetV2 layers once there is more data

---

<!-- _class: lead -->
<!-- _paginate: false -->

# Try it yourself

## `uv run streamlit run app/streamlit_app.py`

Upload a rose, a sunflower or a tulip, and try a cluttered sunflower photo to see where the model struggles.

**github.com/khaldounalhanawi/FloraVision**
