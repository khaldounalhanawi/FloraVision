---
marp: true
theme: default
paginate: true
size: 16:9
title: FloraVision
author: Khaldoun Alhanawi
footer: FloraVision
style: |
  /*
    Design system (presentation-design skill, 6 parameters)
    P1 colour   dominant #FFFFFF · secondary #232323 (cover, close, code) · surface #F3F3F3 · accent #A1FFCB
    P2 type     display Fraunces 600 · body Host Grotesk 400 · labels JetBrains Mono 500
    P3 accent   mint marks the one result to remember on a slide (winning row, takeaway, the command to run)
    P4 motif    hairline rule with a filled dot at its start: section label, strips, list numbers
    P5 data     no vertical rules, grey header bar, winner row in accent, charts left neutral
    P6 avoid    centred layouts, bullets as the only structure, the same layout three slides running
  */
  @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Host+Grotesk:wght@400..700&family=JetBrains+Mono:wght@400..500&display=swap');
  :root {
    --bg: #ffffff; --surface: #f3f3f3; --ink: #232323; --muted: #686868; --line: #dcdcdc;
    --accent: #a1ffcb; --accent-ink: #232323;
    --inv-bg: #232323; --inv-surface: #303030; --inv-ink: #ffffff; --inv-muted: #a4a4a4; --inv-line: #4a4a4a;
    --font-display: "Fraunces", Georgia, serif;
    --font-body: "Host Grotesk", system-ui, sans-serif;
    --font-mono: "JetBrains Mono", ui-monospace, Menlo, monospace;
    --margin-x: 80px;
    --radius: 8px;
  }

  /* ── base ── */
  section {
    font-family: var(--font-body);
    font-weight: 400;
    font-size: 24px;
    line-height: 1.45;
    background: var(--bg);
    color: var(--ink);
    padding: 104px var(--margin-x) 72px;
    justify-content: flex-start !important;
    align-content: start !important;
  }
  h1, h2 {
    font-family: var(--font-display);
    font-weight: 600;
    color: var(--ink);
    letter-spacing: -0.02em;
    line-height: 1.06;
  }
  h2 { font-size: 42px; margin: 0 0 24px; max-width: 26ch; }
  h3 {
    font-family: var(--font-mono); font-size: 14px; font-weight: 500;
    letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted);
    margin: 0 0 12px;
  }
  p, li { max-width: 60ch; }
  p { margin: 0 0 16px; }
  ul, ol { padding-left: 1.1em; margin: 0 0 16px; }
  li { margin: 6px 0; }
  li::marker { color: var(--muted); }
  strong { font-weight: 600; color: var(--ink); }
  em { font-style: normal; color: var(--muted); }

  /* ── motif: section label on a hairline rule, a dot at its start ── */
  header {
    top: 40px; left: var(--margin-x); right: var(--margin-x);
    padding: 0 0 10px 18px;
    border-bottom: 1px solid var(--line);
    font-family: var(--font-mono); font-size: 13px; font-weight: 500;
    letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted);
  }
  header::before {
    content: ""; position: absolute; left: 0; top: 4px;
    width: 8px; height: 8px; border-radius: 50%; background: var(--ink);
  }
  footer {
    left: var(--margin-x); bottom: 28px;
    font-family: var(--font-mono); font-size: 12px; letter-spacing: 0.06em; color: var(--muted);
  }
  section::after {
    content: attr(data-marpit-pagination) " / " attr(data-marpit-pagination-total);
    right: var(--margin-x); bottom: 28px; padding: 0;
    font-family: var(--font-mono); font-size: 12px; letter-spacing: 0.06em; color: var(--muted);
  }

  /* ── data: tables, code, takeaway ── */
  table { font-size: 20px; border-collapse: collapse; border: 0; margin: 0 0 24px; }
  section table th {
    background: var(--surface); color: var(--muted); border: 0;
    font-family: var(--font-mono); font-size: 12px; font-weight: 500;
    letter-spacing: 0.08em; text-transform: uppercase;
  }
  section table td { border: 0; border-bottom: 1px solid var(--line); background: transparent; }
  section table td, section table th { padding: 10px 20px 10px 12px; }
  section table tr { background: transparent !important; }
  section table thead:not(:has(th:not(:empty))) { display: none; }
  section table tbody tr:has(> td:first-child > strong):has(> td:last-child > strong) td {
    background: var(--accent); border-bottom-color: var(--accent);
  }
  code {
    font-family: var(--font-mono); font-size: 0.82em;
    background: var(--surface); color: var(--ink); border-radius: 4px; padding: 1px 6px;
  }
  pre {
    background: var(--inv-bg); border-radius: var(--radius);
    font-size: 15px; line-height: 1.65; padding: 20px 24px; margin: 0 0 28px;
  }
  pre code { background: transparent; color: var(--inv-ink); padding: 0; }
  blockquote {
    border: 0; margin: 8px 0 0; max-width: 58ch;
    background: var(--accent); color: var(--accent-ink);
    border-radius: var(--radius); padding: 18px 24px; font-size: 22px;
  }
  blockquote p { margin: 0; }
  img { border-radius: 2px; }

  /* ── layout: cover and close (typographic monument, dark) ── */
  section.lead {
    background: var(--inv-bg); color: var(--inv-ink);
    padding: 80px var(--margin-x) 72px;
    justify-content: flex-end !important; align-content: end !important;
  }
  section.lead::after { content: none; }
  section.lead h1 {
    color: var(--inv-ink); font-size: 132px; line-height: 0.95;
    letter-spacing: -0.035em; margin: 0 0 28px; max-width: none;
  }
  section.lead h2 {
    font-family: var(--font-body); font-weight: 400; font-size: 30px; line-height: 1.3;
    color: var(--inv-muted); letter-spacing: -0.01em; max-width: 34ch; margin: 0 0 56px;
  }
  section.lead h2 code { background: var(--inv-surface); color: var(--accent); font-size: 0.85em; padding: 4px 12px; }
  section.lead p {
    font-family: var(--font-mono); font-size: 15px; letter-spacing: 0.04em;
    color: var(--inv-muted); margin: 0; max-width: none;
  }
  section.lead p:not(:last-child) { font-family: var(--font-body); font-size: 22px; letter-spacing: 0; margin-bottom: 20px; max-width: 52ch; }
  section.lead strong { color: var(--inv-ink); font-weight: 500; }

  /* ── layout: two columns, the right one leads (problem, conclusion) ── */
  section.cols {
    display: grid; grid-template-columns: 5fr 6fr; column-gap: 72px;
    grid-auto-rows: min-content;
  }
  section.cols > h2 { grid-column: 1 / -1; }
  section.cols > h3 { grid-row: 2; padding-top: 14px; border-top: 1px solid var(--line); }
  section.cols > ul, section.cols > ol { grid-row: 3; }
  section.cols > h3:nth-of-type(1), section.cols > h3:nth-of-type(1) + * { grid-column: 1; }
  section.cols > h3:nth-of-type(2), section.cols > h3:nth-of-type(2) + * { grid-column: 2; }
  section.cols > h3:nth-of-type(2) { border-top-color: var(--ink); }
  section.questions > h3:nth-of-type(2) + ul { list-style: none; padding: 0; }
  section.questions > h3:nth-of-type(2) + ul li {
    font-family: var(--font-display); font-weight: 400; font-size: 32px; line-height: 1.2;
    letter-spacing: -0.01em; margin: 0 0 24px;
  }
  section.questions > h3:nth-of-type(2) + ul li strong { font-weight: 650; }
  section.cols ol { list-style: none; padding: 0; counter-reset: step; }
  section.cols ol li { counter-increment: step; position: relative; padding-left: 44px; margin: 0 0 14px; }
  section.cols ol li::before {
    content: counter(step, decimal-leading-zero); position: absolute; left: 0; top: 4px;
    font-family: var(--font-mono); font-size: 15px; font-weight: 500; color: var(--muted);
  }

  /* ── layout: chart with two annotation columns ── */
  section.chart {
    display: grid; grid-template-columns: 1fr 1fr; column-gap: 56px;
    grid-auto-rows: min-content;
  }
  section.chart > h2, section.chart > p:has(img) { grid-column: 1 / -1; }
  section.chart > p:has(img) { margin: 0 0 20px; }
  section.chart > h3 { grid-row: 3; border-top: 1px solid var(--line); padding-top: 12px; margin: 0 0 6px; }
  section.chart > h3 + p { grid-row: 4; font-size: 21px; }
  section.chart > h3:nth-of-type(1), section.chart > h3:nth-of-type(1) + p { grid-column: 1; }
  section.chart > h3:nth-of-type(2), section.chart > h3:nth-of-type(2) + p { grid-column: 2; }

  /* ── layout: chart with a three-part strip (pattern break) ── */
  section.strip > p:has(img) { margin: 0 0 24px; }
  section.strip ul {
    display: grid; grid-template-columns: repeat(3, 1fr); column-gap: 40px;
    list-style: none; padding: 0; margin: 0;
  }
  section.strip li {
    position: relative; margin: 0; padding: 14px 0 0; font-size: 20px; max-width: none;
    border-top: 1px solid var(--ink);
  }
  section.strip li::before {
    content: ""; position: absolute; left: 0; top: -4.5px;
    width: 8px; height: 8px; border-radius: 50%; background: var(--ink);
  }

  /* ── layout: table, then statement and takeaway side by side ── */
  section.pair {
    display: grid; grid-template-columns: 7fr 5fr; column-gap: 48px;
    grid-auto-rows: min-content;
  }
  section.pair > h2, section.pair > table { grid-column: 1 / -1; }
  section.pair > p { grid-column: 1; grid-row: 3; }
  section.pair > p:has(img) { grid-column: 1 / -1; grid-row: 2; margin: 0 0 24px; }
  section.pair > blockquote { grid-column: 2; grid-row: 3; margin: 0; align-self: start; }

  /* ── split-background slides: keep the picture inside the page margins ── */
  /* Marp resets these figures with all:initial, hence !important */
  section[data-marpit-advanced-background="background"] figure {
    box-sizing: border-box !important; background-origin: content-box !important;
  }
  section[data-marpit-advanced-background-split="right"][data-marpit-advanced-background="background"] figure {
    padding: 104px 80px 72px 24px !important;
  }
  section[data-marpit-advanced-background-split="left"][data-marpit-advanced-background="background"] figure {
    padding: 104px 24px 72px 80px !important;
  }
  /* a left split clips its content column, so its footer is drawn on the full-width overlay layer */
  section[data-marpit-advanced-background-split="left"] > footer { display: none; }
  section[data-marpit-advanced-background="pseudo"][data-marpit-advanced-background-split="left"]::before {
    content: attr(data-footer); position: absolute; left: var(--margin-x); bottom: 28px;
    font-family: var(--font-mono); font-size: 12px; letter-spacing: 0.06em; color: var(--muted);
  }

  /* ── layout: wide chart, one-line headline ── */
  section.wide > h2 { max-width: none; white-space: nowrap; }
  section.wide > p:has(img) { max-width: none; }
  section.wide > p:has(img) img { width: 100%; height: auto; }
  section.wide > p:not(:has(img)) { font-size: 21px; }

  /* ── layout: lede above a full-width table (product) ── */
  section.stack table { display: table; width: 100%; font-size: 18px; }
  section.stack > p { max-width: none; font-size: 22px; margin-bottom: 24px; }

  /* ── a table under a code block takes the block's width ── */
  section pre + table { display: table; width: 100%; }

  /* ── density ── */
  section.small { font-size: 21px; }
  section.small h2 { font-size: 38px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: '' -->

# FloraVision

## Teaching a model to tell roses, sunflowers and tulips apart, from 100 photos each

**Khaldoun Alhanawi** · neuefische AI & Machine Learning Engineering bootcamp

---

<!-- header: 01 · The problem -->
<!-- _class: cols questions -->

## A wrong flower means a wrong care guide

### The situation

- Customers upload a photo of their flower and receive a **care guide**
- Today a staff member picks the guide **by hand**
- Goal: pick it **automatically** for roses, sunflowers and tulips

### The questions

- Given a photo, **which of the three flowers** is it?
- **When can we trust** the answer, and when should a person check it?

---

<!-- header: 02 · The data -->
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

<!-- header: 03 · The method -->
<!-- _class: pair wide -->

## Off the shelf, MobileNetV2 does not know our flowers

![](../reports/figures/imagenet_top_labels.png)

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

<!-- header: 04 · Training -->
<!-- _class: chart -->

## The dense head learns fast and levels off at 86.7 %

![w:820](../reports/figures/curves_dense_head.png)

### Observed

Training accuracy reaches 100 %, validation stays at **52 of 60 photos** from epoch 17 on.

### Interpretation

It overfits a little, as expected with 100 photos per flower, but the validation loss keeps falling.

---

<!-- _class: chart -->

## Augmentation closes the gap, but only reaches 75 %

![w:820](../reports/figures/curves_augmented.png)

### Observed

Training and validation stay close, and both are still rising after 30 epochs.

### Interpretation

The randomly changed photos make learning slower; more epochs might help. *Not tested.*

---

<!-- _class: strip -->

## Hyperband finds 90 % in a short run, but it does not hold

![w:820](../reports/figures/curves_tuned.png)

- Best of **81 settings**: dropout 0.4, no L2, learning rate 1e-3, with **90 %** after 4 epochs
- Retrained for 30 epochs: **86.7 %**, a tie with the dense head
- The validation loss rises after epoch 5: the model overfits, and the 90 % was partly luck on 60 photos

---

<!-- header: 05 · Results -->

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

<!-- _class: small -->

![bg left:34% fit](../reports/figures/confusion_matrix.png)

## Both errors are sunflowers that are not the main subject

![w:500](../reports/figures/misclassified.png)

- All **roses** and **tulips** correct; **8 of 10 sunflowers**
- Sunflowers among other flowers in vases → *tulip*
- Small sunflowers in a misty garden → *rose*
- Two errors are a **hint, not a proven pattern**

---

<!-- _class: pair -->

## The model knows when it is unsure

| Test predictions | Photos | Lowest confidence | Median | Highest |
| :-- | --: | --: | --: | --: |
| correct | 28 | 55 % | 90 % | 100 % |
| **wrong** | **2** | **67 %** | **68 %** | **69 %** |

A threshold of **70 %** sends **6 of 30** photos to a staff member, including **both errors**: no wrong care guide goes out automatically, at the cost of 4 correct photos checked by hand.

> With 30 photos the threshold cannot be set reliably yet, but the direction is clear: **low confidence = ask a person.**

---

<!-- header: 06 · The product -->
<!-- _class: stack -->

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

<!-- header: 07 · Conclusion -->
<!-- _class: cols -->

## Conclusion and next steps

### What we found

- A frozen MobileNetV2 and **3,843 trained parameters** classify **93 %** of new photos correctly
- Augmentation and tuning did **not** beat the plain dense head on this small data set
- The weak spot: **cluttered photos** in which the flower is not the main subject

### What to do next

1. Ask customers for **one flower, close up**, and show the three covered flowers
2. Send **low-confidence** photos to a staff member
3. Collect more varied photos and add an **"other flower"** class
4. **Fine-tune** the top MobileNetV2 layers once there is more data

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: '' -->
<!-- _footer: '' -->

# Try it yourself

## `uv run streamlit run app/streamlit_app.py`

Upload a rose, a sunflower or a tulip, and try a cluttered sunflower photo to see where the model struggles.

**github.com/khaldounalhanawi/FloraVision**
