# Bridging the Sim-to-Real Gap in Semiconductor Visual Program Synthesis via Input Binarization

Official code, data and models for the EUSIPCO 2026 paper:

> **Bridging the Sim-to-Real Gap in Semiconductor Visual Program Synthesis via Input Binarization**
> Yusuke Ohtsubo, Kota Dohi, Koichiro Yawata, Koki Takeshita, Tatsuya Sasaki
> *Hitachi, Ltd. R&D Group, Tokyo, Japan*
> 34th European Signal Processing Conference (EUSIPCO 2026)

📄 [Paper (PDF)](paper/paper_v13.pdf) · 📚 [BibTeX](#citation)

| Artifact | Location |
|---|---|
| 🤗 Fine-tuned model (Qwen3-VL-8B, 3 epochs) | [`utsubo12/qwen3-vl-8b-netdsl-l2`](https://huggingface.co/utsubo12/qwen3-vl-8b-netdsl-l2) |
| 🤗 Synthetic training + eval data (19,200 pairs) | [`utsubo12/netdsl-l2-synthetic-sem`](https://huggingface.co/datasets/utsubo12/netdsl-l2-synthetic-sem) |
| 🤗 MIIC evaluation data + all model outputs | [`utsubo12/miic-netdsl-eval`](https://huggingface.co/datasets/utsubo12/miic-netdsl-eval) |
| 📁 Exact images/DSL behind every paper figure | [`paper_samples/`](paper_samples) (in this repo) |

---

## Overview

We convert SEM (Scanning Electron Microscope) inspection images of semiconductor circuits into
**editable Domain-Specific Language code** (NetDSL-L2). A Vision-Language Model (Qwen3-VL-8B) is
supervised-fine-tuned **solely on synthetic DSL-rendered images**. At inference time, real SEM
images are passed through a **global-threshold binarization** that strips SEM texture and noise,
which bridges the sim-to-real gap.

![Framework overview](paper/paper_figure/overview2.png)

### Main result — MIIC, 1034 real SEM images

| Metric            | Raw input               | **Binary input (ours)**          |
|-------------------|-------------------------|----------------------------------|
| IoU               | 0.2865 ± 0.0802         | **0.3619 ± 0.0882**              |
| Dice coefficient  | 0.4393 ± 0.0980         | **0.5256 ± 0.0912**              |
| BF1 @ 2 px        | 0.4054 ± 0.1106         | **0.4412 ± 0.1098**              |
| SkF1 @ 1 px       | 0.1276 ± 0.0960         | **0.1746 ± 0.1145**              |
| ASSD              | 4.7768 ± 3.4596         | **4.1327 ± 1.2757**              |

Mean ± std over executable outputs. Source of truth:
[`results/dsl2_v3_3epoch_miic_binary_fulldata/summary.json`](results/dsl2_v3_3epoch_miic_binary_fulldata/summary.json)
and its `raw256` counterpart. Please read [Notes on the released artifacts](#notes-on-the-released-artifacts)
for the exact sample counts behind these means.

---

## 1. Install

Tested on NVIDIA H200 (single GPU), Python 3.11, CUDA 12.

```bash
git clone https://github.com/YusukeO/eusipco2026-sem-dsl.git
cd eusipco2026-sem-dsl

python -m venv .venv && source .venv/bin/activate
pip install -U pip wheel
pip install -r requirements.txt
```

**LLaMA-Factory is required for inference, not only for training** — the evaluation scripts drive the
model through `llamafactory.chat.ChatModel`:

```bash
pip install "llamafactory[torch,metrics]"     # or: git clone https://github.com/hiyouga/LLaMA-Factory && pip install -e .
pip install "qwen-vl-utils[decord]"
pip install flash-attn --no-build-isolation   # optional but recommended
```

> If you only want to **verify the DSL renderer and regenerate the paper's figures** (Step 2), you do
> **not** need a GPU, LLaMA-Factory, or PyTorch — `numpy`, `pillow`, `scikit-image` and `scipy` suffice.

---

## 2. Reproduce the paper's figure images — no GPU required

Everything needed is already committed under [`paper_samples/`](paper_samples): for each of the six
images in Fig. 4, the original MIIC file, every preprocessing stage, the DSL the model generated in
both conditions, and the rendering of that DSL.

```bash
python -m src.reproduce_paper_figures --mode render-only
```

This re-executes the shipped DSL through the renderer and checks the result **pixel-for-pixel**
against the images printed in the paper, re-derives the binarized inputs from the original JPEGs, and
recomputes IoU/Dice. Expected output:

```
  test_normal_00169 [raw   ] render == paper figure: OK
  test_normal_00169 [binary] render == paper figure: OK
  test_normal_00169 binarization reproduces shipped GT: OK
  test_normal_00169 IoU  binary=0.6280 (stored 0.6280)  raw=0.3129 (stored 0.3129)
  ...
contact sheet -> results/paper_figure_repro/reproduced_figure4.png
RESULT: all checks passed
```

`reproduced_figure4.png` is the four-column contact sheet in the paper's column order:
*input (raw) | input (binary) | output (raw) | output (binary)*.

### What each sample directory contains

```
paper_samples/fig3_qualitative/row1_test_normal_00169/
├── 01_input_original.jpg           # original MIIC image, 512x512 grayscale
├── 02_input_raw_resized256.png     # LANCZOS resize to 256x256  -> raw-input condition
├── 03_input_binary_thr96.png       # resize + global threshold 96 -> binary-input condition
├── 04_ground_truth.png             # GT for BOTH conditions (identical to 03)
├── 05_pred_from_raw.dsl            # DSL generated from the raw input
├── 06_pred_from_raw_rendered.png   # that DSL, rendered
├── 07_pred_from_binary.dsl         # DSL generated from the binary input
├── 08_pred_from_binary_rendered.png
└── metrics.json                    # every structural metric for this sample
```

`paper_samples/fig2_dsl_examples/` holds the three hand-authored NetDSL-L2/L1/L0 programs and
renderings used in Fig. 2, alongside the MIIC binary images they were written to approximate.

---

## 3. Reproduce the paper's figure images with the pretrained weights

This re-runs the VLM instead of trusting the shipped DSL. Requires a GPU (≈ 20 GB VRAM) and
LLaMA-Factory. Weights download automatically from the Hub.

```bash
python -m src.reproduce_paper_figures \
    --mode full \
    --model-dir utsubo12/qwen3-vl-8b-netdsl-l2 \
    --raw-dir    data/miic_iad/normal_img \
    --binary-dir data/miic_iad/preprocessed_thr96_normal \
    --output-dir results/paper_figure_repro_full
```

It prints the freshly generated IoU next to the paper's value for each sample and writes the DSL,
renderings and a new contact sheet to `--output-dir`.

> **Expect small numerical differences.** Generation is sampling-based, so the DSL text varies
> between runs and metrics move by a few points. The robust, reproducible claim is the **ordering**:
> binary-input IoU exceeds raw-input IoU on all six samples.

You need the MIIC images for this step — see Step 4.

---

## 4. Get the data

### 4.1 MIIC evaluation data (real SEM images)

Derived from the public MIIC dataset (Huang et al., ICIP 2021,
DOI [10.1109/ICIP42928.2021.9506454](https://doi.org/10.1109/ICIP42928.2021.9506454)). We redistribute
the copies used in the paper, together with every model output, so the evaluation is reproducible:

```bash
hf download utsubo12/miic-netdsl-eval --repo-type dataset --local-dir data/hf_miic

mkdir -p data/miic_iad
tar xzf data/hf_miic/raw/miic_normal_original.tar.gz     -C data/miic_iad   # -> normal_img/            (1035 jpg)
tar xzf data/hf_miic/raw/miic_binary_thr96.tar.gz        -C data/miic_iad   # -> preprocessed_thr96_normal/ (1034 png)
```

Or load it as a dataframe, with images and metrics already joined:

```python
from datasets import load_dataset
ds = load_dataset("utsubo12/miic-netdsl-eval", split="test")
ds[0]["image_binary_thr96"]   # PIL image, 256x256
ds[0]["binary_dsl"]           # the DSL the model produced
ds[0]["binary_iou"]           # its IoU against the GT
```

To regenerate the binarized GT from the originals yourself:

```bash
python src/miic_binarize_thr96.py \
    --in-root  data/miic_iad/normal_img \
    --out-root data/miic_iad/preprocessed_thr96_normal
```

This resizes to 256×256 with LANCZOS **and then** applies the global threshold — both steps matter
(see [Notes](#notes-on-the-released-artifacts)).

### 4.2 Synthetic training data

Either download the exact corpus the released model was trained on:

```bash
hf download utsubo12/netdsl-l2-synthetic-sem --repo-type dataset --local-dir data/hf_synth
tar xzf data/hf_synth/raw/dsl2_sem_v3.tar.gz -C data/          # -> data/dsl2_sem_v3/
```

…or regenerate it from source (deterministic, same seed):

```bash
python -m src.dsl2_dataset_v3 --out-root data/dsl2_sem_v3 --seed 42
```

19,200 image–DSL pairs (18,900 train / 300 eval) across Vertical Stripe, Horizontal Line and
Manhattan topologies.

---

## 5. Full evaluation on all 1034 MIIC images

Reproduces Table I. Roughly 3–5 hours per condition on one H200. Both runs checkpoint to
`checkpoint.json` and resume automatically if interrupted.

**Binary input (proposed):**

```bash
CUDA_VISIBLE_DEVICES=0 python src/eval_dsl2_v3_miic_fulldata.py \
    --model-dir   utsubo12/qwen3-vl-8b-netdsl-l2 \
    --input-type  binary \
    --binary-dir  data/miic_iad/preprocessed_thr96_normal \
    --raw-dir     data/miic_iad/normal_img \
    --output-dir  results/dsl2_v3_3epoch_miic_binary_fulldata
```

**Raw input (baseline):**

```bash
CUDA_VISIBLE_DEVICES=0 python src/eval_dsl2_v3_miic_fulldata.py \
    --model-dir   utsubo12/qwen3-vl-8b-netdsl-l2 \
    --input-type  raw \
    --resize-raw \
    --binary-dir  data/miic_iad/preprocessed_thr96_normal \
    --raw-dir     data/miic_iad/normal_img \
    --output-dir  results/dsl2_v3_3epoch_miic_raw256_fulldata
```

`--binary-dir` always supplies the **ground truth**, in both conditions — that is what makes the
comparison fair. `--resize-raw` is mandatory for the raw condition (the model's canvas is 256×256).

Each run writes `dsl/`, `rendered/`, `results.json` (per sample) and `summary.json` (aggregate).
Our own outputs are committed under `results/` for comparison, and the full `rendered/` sets are in
the `utsubo12/miic-netdsl-eval` dataset under `raw/outputs_*.tar.gz`.

### Reports and the MDL analysis (Fig. 5)

```bash
python src/create_fulldata_reports_v2.py
```

Produces the per-sample comparison report and
`results/mdl_physics_fulldata_3epoch/plot{1..6}_*.png`, of which `plot1_gzip_vs_residual.png` is
Fig. 5. The underlying points are committed as `mdl_binary_data.json` / `mdl_raw_data.json`.

---

## 6. Train from scratch

Only needed if you do not want the released weights.

```bash
# 6.1 build the SFT file (registers `dsl2_v3_alpaca` in data/dataset_info.json)
python -m src.prepare_dsl2_sft_dataset --data-root data/dsl2_sem_v3 --dsl-level l2

# 6.2 fine-tune Qwen3-VL-8B for 3 epochs
CUDA_VISIBLE_DEVICES=0 llamafactory-cli train configs/qwen3_vl_8b_dsl2_v3_l2_3epoch.yaml
```

The ready-made SFT file is also on the Hub as
`utsubo12/netdsl-l2-synthetic-sem/llamafactory/dsl2_alpaca.json`, so you can skip 6.1.

| Setting                     | Value                            |
|-----------------------------|----------------------------------|
| Base model                  | `Qwen/Qwen3-VL-8B-Instruct`      |
| Template                    | `qwen3_vl_nothink`               |
| Vision encoder / projector  | **Trainable** (not frozen)       |
| Per-device batch size       | 8                                |
| Gradient accumulation       | 12 (effective batch 96)          |
| Learning rate               | 2.0 × 10⁻⁵ (cosine, 10 % warmup) |
| Weight decay                | 0.01                             |
| Max grad norm               | 1.0                              |
| Epochs                      | 3                                |
| Precision                   | pure BF16 + gradient checkpointing |

Checkpoints land in `checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/`.

### The inference prompt

Every training record and every evaluation call uses this single instruction verbatim. Reproducing
the paper's numbers requires using it unchanged:

```
You are given a binary SEM-like image. Generate the NetDSL-L2 program that reproduces this image.

NetDSL-L2 Syntax:
- CANVAS W H: Set canvas size (256x256)
- WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments: Manhattan wiring with optional dogbone caps
  - x0, y0: start position
  - base_w: line width
  - cap_s_len, cap_s_w: start cap length and width (0 for none)
  - cap_e_len, cap_e_w: end cap length and width (0 for none)
  - segments: H length or V length sequence
- VIA x y r: Circle at (x,y) with radius r
```

---

## DSL specification (NetDSL-L2)

```
CANVAS 256 256
WIRE2 12 0 10  0 0  30 14  V 60
VIA   35 40 6
```

- `CANVAS W H` — canvas size.
- `WIRE2 x0 y0 base_w  cap_s_len cap_s_w  cap_e_len cap_e_w  <segments>` — a Manhattan wire from
  `(x0,y0)` of width `base_w`, with optional "dogbone" end caps, routed as a chain of `H <len>` /
  `V <len>` relative movements.
- `VIA x y r` — a circular via of radius `r` at `(x,y)`.

The reference parser, lowering passes and renderer are `src/dsl2_runtime.py` and `src/pattern_dsl.py`.
Render a program in three lines:

```python
from src.dsl2_runtime import render_program_l2
img = render_program_l2(open("paper_samples/fig3_qualitative/row1_test_normal_00169/07_pred_from_binary.dsl").read())
img.save("out.png")
```

`dsl2_handbook/` documents the L2 → L1 → L0 lowering chain with worked examples.

> **Naming.** Eq. (2) of the paper writes this primitive as `WIRE`; the concrete NetDSL-L2 token is
> `WIRE2`. `WIRE` is the NetDSL-**L1** keyword, which carries width as separate `SETW` state.

---

## Repository layout

```
.
├── paper/                     # LaTeX source + every figure asset (compiles as-is)
│   ├── paper_v13.tex / .pdf / .bbl / IEEEtran.cls / references.bib
│   ├── paper_figure/          # Fig. 1 (overview), incl. editable .svg
│   ├── dsl2_handbook/images/  # Fig. 2 renderings
│   ├── data/ · results/       # Fig. 4 and Fig. 5 assets, at the paths the .tex expects
├── paper_samples/             # ← the images/DSL behind Fig. 2 and Fig. 4, organised per sample
├── src/                       # pipeline (active scripts listed below) + earlier ablations
├── configs/                   # LLaMA-Factory training configs
├── results/                   # committed aggregates: summary.json, results.json, MDL data, plots
└── dsl2_handbook/             # NetDSL L2/L1/L0 handbook with worked examples
```

Active pipeline:

| Script | Role |
|---|---|
| `src/dsl2_dataset_v3.py` | synthetic dataset generator |
| `src/prepare_dsl2_sft_dataset.py` | format for LLaMA-Factory SFT |
| `src/dsl2_runtime.py`, `src/pattern_dsl.py` | DSL parser / lowering / renderer |
| `src/miic_binarize_thr96.py` | MIIC preprocessing (resize + threshold) |
| `src/eval_dsl2_v3_miic_fulldata.py` | full-data MIIC inference + metrics |
| `src/structural_metrics.py` | IoU, Dice, BF1, SkF1, ASSD, HD95 |
| `src/create_fulldata_reports_v2.py` | comparison report + MDL analysis |
| `src/reproduce_paper_figures.py` | **reproduce Fig. 4 (this repo's quickstart)** |

Other files in `src/` are earlier ablations, kept for historical completeness.

To rebuild the PDF:

```bash
cd paper && latexmk -pdf paper_v13.tex
```

---

## Notes on the released artifacts

Points where the artifacts are more specific than the manuscript. They do not change any conclusion,
but you need them to reproduce the numbers exactly.

1. **The binarization threshold is 96, and it is applied *after* a resize.** The paper's §III-D says
   "100"; the released data, `src/miic_binarize_thr96.py` and both `summary.json` files
   (`"gt_type": "binary_thr96"`) all use **96**. Verified by pixel-exact reproduction: thresholding
   the LANCZOS-resized image at 96 reproduces the shipped ground truth with **0 of 65,536 pixels**
   differing, whereas 100 differs on 338. Also note the manuscript does not mention that the native
   512×512 MIIC images are **resampled to 256×256 (LANCZOS) before thresholding** — the threshold is
   only meaningful on resampled pixels. `--mode render-only` in Step 2 asserts both facts.

2. **Sample counts behind Table I.** The raw-input run covers all 1034 images (1019 executable,
   98.5 %). The binary-input run crashed and was resumed; the resume restored the *processed-names*
   list but not the corresponding result objects, so its `summary.json` aggregates **986** samples
   (957 executable → the 97.1 % in the paper is 957/986, not 957/1034). The 48 dropped samples still
   have their DSL and renderings on disk — `dsl/` holds all 1034 and `rendered/` holds 1005 — so
   metrics over the full set can be recomputed without re-running the model. Doing so gives IoU
   0.3628 / Dice 0.5265 versus the reported 0.3619 / 0.5256, and a true executability of 1005/1034 =
   97.2 %. Consequently Table I is an **unpaired** comparison (binary n=957, raw n=1019; intersection
   946).

3. **Actual generator ranges.** `src/dsl2_dataset_v3.py` and `data/dsl2_sem_v3/metadata.json` use
   `w_base ∈ {7..13}`, `N_band ∈ {7..15}` and `N_lane ∈ {12..20}`. §III-B prints 7–15, U(8,16) and
   U(12,24) respectively. The other parameters in that paragraph (`N_col`, `p_wire`, `p_gap`,
   `p_bend`), the 256×256 canvas, the salt-noise rate 0.01 and the 19,200/18,900/300 counts all match
   the code exactly.

4. **Table II is produced by the 1-epoch checkpoint.** Its values (IoU 0.4760, Dice 0.6340) come from
   `results/dsl2_v3_synth_l2/` (`checkpoint-197`, `num_train_epochs: 1`). The 3-epoch model used
   everywhere else scores IoU 0.5270 / Dice 0.6794 on the same 300 synthetic samples
   (`results/dsl2_v3_3epoch_synth_l2/summary.json`), with a 91.0 % execution rate. Both summaries are
   committed here so the comparison is checkable. The paper's qualitative point — real-image scores
   remain below synthetic ones — holds either way, and is in fact stronger with the 3-epoch numbers.

5. **`test_normal_01035.jpg` is not a decodable image.** `normal_img/` holds 1035 files but one is
   corrupt, which `src/miic_binarize_thr96.py` skips silently — hence 1034 ground-truth images. The
   paper's "1034" is right; re-runners should expect the silent drop.

6. **Metrics computed but not tabulated.** The pipeline also emits HD95 (which favours binary input:
   13.71 vs 17.00) and four topology-delta metrics that favour the raw baseline (`x_proj_corr`,
   `delta_components`, `delta_endpoints`, `delta_euler`). All are in both `summary.json` files.

---

## Citation

```bibtex
@inproceedings{ohtsubo2026bridging,
  author    = {Ohtsubo, Yusuke and Dohi, Kota and Yawata, Koichiro and
               Takeshita, Koki and Sasaki, Tatsuya},
  title     = {Bridging the Sim-to-Real Gap in Semiconductor Visual Program
               Synthesis via Input Binarization},
  booktitle = {Proceedings of the 34th European Signal Processing Conference (EUSIPCO)},
  year      = {2026},
  publisher = {EURASIP},
  note      = {Accepted; final citation/DOI to be updated upon publication}
}
```

The block above is a **placeholder** predicted from the accepted manuscript and the EUSIPCO numbering
convention. Replace it with the official IEEE-Xplore citation once the proceedings appear.

---

## License

Source code: [MIT](LICENSE).

`paper/paper_v13.pdf` is the **author's accepted version**; the version of record is published by
IEEE/EURASIP under their copyright terms.

The MIIC-derived images redistributed in `paper_samples/` and in the
`utsubo12/miic-netdsl-eval` dataset originate from the public MIIC dataset of Huang et al.
(ICIP 2021) and remain subject to its terms; please cite that work if you use them.

## Acknowledgements

Conducted at Hitachi, Ltd. R&D Group. We thank the authors of the
[MIIC dataset](https://doi.org/10.1109/ICIP42928.2021.9506454) for releasing real SEM circuit images,
and the Qwen team for [Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct).

## Contact

Yusuke Ohtsubo — `yusuke.ohtsubo.nb@hitachi.com`
