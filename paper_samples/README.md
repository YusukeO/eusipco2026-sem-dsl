# Paper samples

Every image printed in the paper, with the data behind it. Regenerate and verify the whole bundle
with:

```bash
python -m src.reproduce_paper_figures --mode render-only     # no GPU needed
```

## `fig3_qualitative/` — Fig. 4 of the paper

Six MIIC images, in the paper's row order. Each directory carries the complete chain from the
original SEM image to the reconstruction:

| File | What it is |
|---|---|
| `01_input_original.jpg` | original MIIC image, 512×512 grayscale |
| `02_input_raw_resized256.png` | LANCZOS resize to 256×256 — **the raw-input condition** (Fig. 4 col. 1) |
| `03_input_binary_thr96.png` | resize + global threshold 96 — **the binary-input condition** (col. 2) |
| `04_ground_truth.png` | ground truth for *both* conditions (byte-identical to `03`) |
| `05_pred_from_raw.dsl` | NetDSL-L2 the model generated from `02` |
| `06_pred_from_raw_rendered.png` | `05` executed by the renderer (col. 3) |
| `07_pred_from_binary.dsl` | NetDSL-L2 the model generated from `03` |
| `08_pred_from_binary_rendered.png` | `07` executed by the renderer (col. 4) |
| `metrics.json` | every structural metric for this sample, both conditions |

| Row | Sample | IoU (binary) | IoU (raw) |
|---|---|---|---|
| 1 | `test_normal_00169` | 0.6280 | 0.3129 |
| 2 | `test_normal_00721` | 0.5659 | 0.3163 |
| 3 | `test_normal_00057` | 0.3592 | 0.1805 |
| 4 | `test_normal_00758` | 0.3833 | 0.3213 |
| 5 | `test_normal_00686` | 0.3698 | 0.2601 |
| 6 | `test_normal_00692` | 0.3422 | 0.1756 |

Binary input wins on all six. Rows are ordered by increasing structural complexity, which is why
reconstruction quality degrades down the figure.

`fig3_metrics.json` is the same per-sample data collected into one file.

## `fig2_dsl_examples/` — Fig. 2 of the paper

Three NetDSL programs illustrating the language, with their renderings.

| File | What it is |
|---|---|
| `01_input_original.jpg` | the original MIIC image |
| `02_input_raw_resized256.png` | its 256×256 resize |
| `reference_miic_binary_thr96.png` | the binarized image the program was written to approximate |
| `handwritten_l2.dsl` | **NetDSL-L2** — the listing shown in the paper |
| `handwritten_l1.dsl` | mechanical lowering to NetDSL-L1 |
| `handwritten_l0.dsl` | mechanical lowering to PixelDSL-L0 |
| `rendered.png` | the rendered program (the image in Fig. 2) |

| Directory | Fig. 2 panel | Topology |
|---|---|---|
| `sample_00041` | (a) | Manhattan wiring |
| `sample_00056` | (b) | Horizontal lines |
| `sample_00057` | (c) | Vertical stripes |

> These three programs are **hand-authored** to demonstrate the language — they are not model output
> and not drawn from the synthetic training set. Panel (b) uses `base_w = 14`, which is outside the
> generator's `{7..13}` range. See `dsl2_handbook/` for the full L2 → L1 → L0 lowering walkthrough.

## Provenance

The MIIC images are from the public dataset of Huang et al., ICIP 2021
([DOI 10.1109/ICIP42928.2021.9506454](https://doi.org/10.1109/ICIP42928.2021.9506454)) and remain
subject to its terms. All 1034 evaluation images and both complete sets of model outputs are on the
Hub: [`utsubo12/miic-netdsl-eval`](https://huggingface.co/datasets/utsubo12/miic-netdsl-eval).
