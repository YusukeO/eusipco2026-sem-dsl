# Bridging the Sim-to-Real Gap in Semiconductor Visual Program Synthesis via Input Binarization

Official code and supplementary material for the EUSIPCO 2026 paper:

> **Bridging the Sim-to-Real Gap in Semiconductor Visual Program Synthesis via Input Binarization**
> Yusuke Ohtsubo, Kota Dohi, Koichiro Yawata, Koki Takeshita, Tatsuya Sasaki
> *Hitachi, Ltd. R&D Group, Tokyo, Japan*
> 34th European Signal Processing Conference (EUSIPCO 2026)

📄 [Paper (PDF)](paper/paper_v13.pdf) · 📚 [BibTeX](#citation) · 🤗 [Pretrained model](#pretrained-checkpoints)

---

## Overview

We propose a visual program synthesis framework that converts SEM (Scanning Electron Microscope) inspection images of semiconductor circuits into **editable Domain-Specific Language (DSL) code** (NetDSL-L2). A Vision-Language Model (Qwen3-VL-8B) is supervised-fine-tuned **solely on synthetic DSL-rendered images**. At inference time, real SEM images are passed through a simple **global-threshold binarization** to bridge the sim-to-real gap by stripping SEM-specific texture and noise.

![Framework overview](paper/figure_overview.png)

### Main result

On the MIIC dataset (1034 test images), binarized input substantially improves all retained structural metrics over the raw-input baseline:

| Metric            | Raw input               | **Binary input (ours)**          |
|-------------------|-------------------------|----------------------------------|
| IoU               | 0.2865 ± 0.0802         | **0.3619 ± 0.0882**              |
| Dice coefficient  | 0.4393 ± 0.0980         | **0.5256 ± 0.0912**              |
| BF1 @ 2 px        | 0.4054 ± 0.1106         | **0.4412 ± 0.1098**              |
| SkF1 @ 1 px       | 0.1276 ± 0.0960         | **0.1746 ± 0.1145**              |
| ASSD              | 4.7768 ± 3.4596         | **4.1327 ± 1.2757**              |

Mean ± std over executable outputs (957 binary / 1019 raw of 1034 images).

---

## Repository layout

```
.
├── README.md
├── LICENSE                    # MIT
├── CITATION.cff
├── requirements.txt
├── paper/
│   ├── paper_v13.pdf          # Accepted manuscript
│   ├── paper_v13.tex          # LaTeX source
│   └── references.bib
├── configs/
│   └── qwen3_vl_8b_dsl2_v3_l2_3epoch.yaml   # Main LLaMA-Factory training config
├── src/
│   ├── dsl2_dataset_v3.py             # Synthetic dataset generator (v3, 19,200 samples)
│   ├── prepare_dsl2_sft_dataset.py    # Format dataset for LLaMA-Factory SFT
│   ├── pattern_dsl.py                 # DSL parser, renderer, executor (NetDSL-L2)
│   ├── structural_metrics.py          # IoU, Dice, BF1, SkF1, ASSD, HD95
│   ├── eval_dsl2_v3_miic_fulldata.py  # Full-data MIIC inference (with resume)
│   ├── create_fulldata_reports_v2.py  # Aggregate metrics + comparison report
│   ├── analysis_mdl_physics_v3.py     # MDL (gzip vs residual entropy) analysis
│   └── ...                            # Additional ablation / earlier-version scripts
└── (results/, data/, checkpoints/)    # Generated locally; not tracked
```

The scripts named above are the **active pipeline** used to produce all numbers in the paper. Other files in `src/` correspond to earlier ablations kept for full historical reproducibility.

---

## Setup

### 1. Environment

Tested on NVIDIA H200 (single GPU, 1× 141 GB), Python 3.11, CUDA 12.

```bash
git clone https://github.com/YusukeO/eusipco2026-sem-dsl.git
cd eusipco2026-sem-dsl

python -m venv .venv && source .venv/bin/activate
pip install -U pip wheel
pip install -r requirements.txt
```

Key dependencies:

- `torch >= 2.4` with CUDA
- `transformers >= 4.45` (Qwen3-VL support)
- `qwen-vl-utils[decord]`
- `flash-attn` (recommended)
- [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) — install separately for the training step
- `numpy`, `pillow`, `opencv-python`, `scikit-image`, `scipy`, `matplotlib`, `pandas`, `tqdm`, `pyyaml`

### 2. Data

- **Synthetic training data** is generated locally from the DSL (see Step 3.1 below). No external download.
- **MIIC dataset** (real SEM evaluation set) is the public release from Huang et al., *ICIP 2021* (DOI [10.1109/ICIP42928.2021.9506454](https://doi.org/10.1109/ICIP42928.2021.9506454)). Place its `normal_img/` folder under `data/miic_iad/normal_img/` and the binarized version (global threshold 96) under `data/miic_iad/preprocessed_thr96_normal/`. The binarization helper is provided as `src/miic_binarize_thr96.py`.

---

## Quickstart: reproducing the paper

### 3.1 Generate the synthetic dataset (v3)

```bash
python -m src.dsl2_dataset_v3 \
    --out-root data/dsl2_sem_v3 \
    --seed 42
```

Produces ~19,200 image–DSL pairs (18,900 train / 300 eval) across Vertical Stripe, Horizontal Line, and Manhattan topologies, with randomized structural parameters as described in §III-B of the paper.

### 3.2 Convert to LLaMA-Factory SFT format

```bash
python -m src.prepare_dsl2_sft_dataset \
    --data-root data/dsl2_sem_v3 \
    --dsl-level l2
```

This registers a dataset named `dsl2_v3_alpaca` in `data/dataset_info.json` for LLaMA-Factory.

### 3.3 Fine-tune Qwen3-VL-8B (3 epochs)

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli train \
    configs/qwen3_vl_8b_dsl2_v3_l2_3epoch.yaml
```

Salient hyperparameters (full set in the YAML):

| Setting                          | Value                       |
|----------------------------------|-----------------------------|
| Base model                       | `Qwen/Qwen3-VL-8B-Instruct` |
| Template                         | `qwen3_vl_nothink`          |
| Vision encoder / projector       | **Trainable** (not frozen)  |
| Per-device batch size            | 8                           |
| Gradient accumulation            | 12 (effective batch 96)     |
| Learning rate                    | 2.0 × 10⁻⁵ (cosine, 10 % warmup) |
| Weight decay                     | 0.01                        |
| Epochs                           | 3                           |
| Precision                        | pure BF16 + gradient checkpointing |

Checkpoints are saved per epoch to `checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/`.

### 3.4 Evaluate on full MIIC (1034 images)

**Binary input** (proposed):

```bash
CUDA_VISIBLE_DEVICES=0 python src/eval_dsl2_v3_miic_fulldata.py \
    --model-dir checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch \
    --input-dir data/miic_iad/preprocessed_thr96_normal \
    --gt-dir    data/miic_iad/preprocessed_thr96_normal \
    --output-dir results/dsl2_v3_3epoch_miic_binary_fulldata \
    --input-type binary
```

**Raw input** (baseline, with 256 × 256 resize):

```bash
CUDA_VISIBLE_DEVICES=0 python src/eval_dsl2_v3_miic_fulldata.py \
    --model-dir checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch \
    --input-dir data/miic_iad/normal_img \
    --gt-dir    data/miic_iad/preprocessed_thr96_normal \
    --output-dir results/dsl2_v3_3epoch_miic_raw256_fulldata \
    --input-type raw \
    --resize-raw
```

**Important**: in both conditions the **ground truth is the binarized real image** (`preprocessed_thr96_normal`) so the comparison is fair. The evaluator writes per-sample DSL into `dsl/`, rendered PNGs into `rendered/`, raw metrics into `results.json`, and aggregates into `summary.json`. Both runs can be resumed from `checkpoint.json` if interrupted.

### 3.5 Aggregate reports and MDL analysis

```bash
python src/create_fulldata_reports_v2.py
```

Generates:
- `results/binary_vs_raw256_fulldata_report_v2.md` — per-sample side-by-side comparison
- `results/mdl_physics_fulldata_3epoch/mdl_fulldata_report.md` — MDL analysis
- `results/mdl_physics_fulldata_3epoch/plot{1..6}_*.png` — the scatter plots used in Fig. 4 of the paper

---

## Pretrained checkpoints

The fine-tuned Qwen3-VL-8B weights (3 epochs on the v3 synthetic dataset) are released on HuggingFace Hub:

🤗 **[utsubo12/qwen3-vl-8b-netdsl-l2](https://huggingface.co/utsubo12/qwen3-vl-8b-netdsl-l2)** (≈ 16 GB, BF16, MIT)

Skip Step 3.3 and pass the HuggingFace repo ID directly to `--model-dir`:

```bash
CUDA_VISIBLE_DEVICES=0 python src/eval_dsl2_v3_miic_fulldata.py \
    --model-dir utsubo12/qwen3-vl-8b-netdsl-l2 \
    --input-dir data/miic_iad/preprocessed_thr96_normal \
    --gt-dir    data/miic_iad/preprocessed_thr96_normal \
    --output-dir results/dsl2_v3_3epoch_miic_binary_fulldata \
    --input-type binary
```

Or use it directly with `transformers`:

```python
from transformers import AutoProcessor, AutoModelForImageTextToText
import torch
model = AutoModelForImageTextToText.from_pretrained(
    "utsubo12/qwen3-vl-8b-netdsl-l2",
    torch_dtype=torch.bfloat16, device_map="cuda",
)
processor = AutoProcessor.from_pretrained("utsubo12/qwen3-vl-8b-netdsl-l2")
```

---

## DSL specification (NetDSL-L2)

The DSL describes Manhattan-routed circuit layouts with three primitives:

```
CANVAS W H
WIRE   x0 y0 w_base  l_s w_s  l_e w_e  <segments>
VIA    x  y  r
```

where `<segments>` is a chain of `H <length>` / `V <length>` relative movements. See `src/pattern_dsl.py` for the reference parser/renderer and §III-A of the paper for the formal definition.

Example:

```
CANVAS 256 256
WIRE   0 12 8  0 0  0 0  H 256
WIRE   12 0 10  0 0  30 14  V 60
VIA    35 40 6
```

---

## Citation

If you use this code, please cite:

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

The bibliographic block above is a **placeholder predicted** from the accepted manuscript and the EUSIPCO numbering convention (EUSIPCO 2025 was the 33rd edition). Please replace with the official IEEE-Xplore-issued citation once the proceedings are published.

---

## License

The source code in this repository is released under the [MIT License](LICENSE).

The accepted manuscript (`paper/paper_v13.pdf`) is the **author's accepted version**. The version of record will be published by IEEE/EURASIP and is subject to their copyright terms.

---

## Acknowledgements

This work was conducted at Hitachi, Ltd. R&D Group. We thank the authors of the [MIIC dataset](https://doi.org/10.1109/ICIP42928.2021.9506454) for making real SEM circuit images publicly available, and the Qwen team for releasing [Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct).

## Contact

Yusuke Ohtsubo — `yusuke.ohtsubo.nb@hitachi.com`
