# Synthetic Data Full Evaluation Report (3-Epoch Model)

**Generated**: 2025-12-26 02:08:20
**Model**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/checkpoint-591
**Data**: data/dsl2_sem_v3/eval/
**Total Samples**: 300
**Successful**: 293

---

## Summary Statistics

| Metric | Value |
|--------|-------|
| Execution Rate | 97.7% |
| Mean IoU | 0.4760 |
| Mean Dice | 0.6340 |
| Mean BF1@2px | 0.5313 |
| Mean SkF1@1px | 0.3055 |
| Mean ASSD | 3.4271 |
| Mean HD95 | 11.6050 |
| Mean X-Corr | 0.4407 |
| Mean Y-Corr | 0.4856 |
| Mean ΔComponents | 319.10 |
| Mean ΔEndpoints | 25.32 |
| Mean ΔJunctions | 22.58 |
| Mean ΔEuler | 319.02 |

### Per-Pattern Statistics

| Pattern | Count | Exec% | IoU | Dice | BF1 | SkF1 | ASSD | HD95 |
|---------|-------|-------|-----|------|-----|------|------|------|
| vertical_stripe | 48 | 85.4% | 0.478 | 0.616 | 0.611 | 0.349 | 3.25 | 12.06 |
| horizontal_line | 15 | 100.0% | 0.686 | 0.786 | 0.784 | 0.582 | 1.85 | 5.61 |
| manhattan | 237 | 100.0% | 0.462 | 0.627 | 0.502 | 0.281 | 3.56 | 11.91 |

---

## Per-Sample Results (All 300 Samples)

### Sample 1: vertical_eval_00000 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00000_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.496 |
| Dice | 0.663 |
| BF1@2px | 0.692 |
| SkF1@1px | 0.312 |
| ASSD | 2.096 |
| HD95 | 6.000 |
| X-Corr | 0.227 |
| Y-Corr | 0.832 |
| ΔComp | 256 |
| ΔEnd | 12 |
| ΔJunc | 5 |
| ΔEuler | 256 |

---

### Sample 2: vertical_eval_00001 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00001_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.487 |
| Dice | 0.655 |
| BF1@2px | 0.625 |
| SkF1@1px | 0.263 |
| ASSD | 2.134 |
| HD95 | 5.000 |
| X-Corr | 0.282 |
| Y-Corr | 0.794 |
| ΔComp | 280 |
| ΔEnd | 24 |
| ΔJunc | 8 |
| ΔEuler | 280 |

---

### Sample 3: vertical_eval_00002 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00002_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.364 |
| Dice | 0.534 |
| BF1@2px | 0.483 |
| SkF1@1px | 0.131 |
| ASSD | 3.697 |
| HD95 | 12.000 |
| X-Corr | 0.161 |
| Y-Corr | 0.659 |
| ΔComp | 282 |
| ΔEnd | 24 |
| ΔJunc | 11 |
| ΔEuler | 282 |

---

### Sample 4: vertical_eval_00003 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00003.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00003_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.416 |
| Dice | 0.588 |
| BF1@2px | 0.568 |
| SkF1@1px | 0.261 |
| ASSD | 2.531 |
| HD95 | 6.708 |
| X-Corr | 0.205 |
| Y-Corr | 0.563 |
| ΔComp | 289 |
| ΔEnd | 23 |
| ΔJunc | 9 |
| ΔEuler | 289 |

---

### Sample 5: vertical_eval_00004 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00004_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.111 |
| Dice | 0.199 |
| BF1@2px | 0.180 |
| SkF1@1px | 0.006 |
| ASSD | 11.878 |
| HD95 | 53.617 |
| X-Corr | -0.125 |
| Y-Corr | 0.545 |
| ΔComp | 462 |
| ΔEnd | 67 |
| ΔJunc | 4 |
| ΔEuler | 462 |

---

### Sample 6: vertical_eval_00005 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00005.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00005_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.129 |
| Dice | 0.229 |
| BF1@2px | 0.145 |
| SkF1@1px | 0.009 |
| ASSD | 14.424 |
| HD95 | 75.934 |
| X-Corr | 0.241 |
| Y-Corr | 0.194 |
| ΔComp | 420 |
| ΔEnd | 62 |
| ΔJunc | 8 |
| ΔEuler | 420 |

---

### Sample 7: vertical_eval_00006 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00006_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 8: vertical_eval_00007 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00007_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 9: vertical_eval_00008 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00008.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00008_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.481 |
| Dice | 0.649 |
| BF1@2px | 0.585 |
| SkF1@1px | 0.220 |
| ASSD | 2.238 |
| HD95 | 5.000 |
| X-Corr | 0.163 |
| Y-Corr | 0.158 |
| ΔComp | 213 |
| ΔEnd | 3 |
| ΔJunc | 10 |
| ΔEuler | 213 |

---

### Sample 10: vertical_eval_00009 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00009.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00009_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.854 |
| Dice | 0.921 |
| BF1@2px | 0.971 |
| SkF1@1px | 0.939 |
| ASSD | 0.747 |
| HD95 | 2.000 |
| X-Corr | 0.869 |
| Y-Corr | 0.568 |
| ΔComp | 207 |
| ΔEnd | 12 |
| ΔJunc | 21 |
| ΔEuler | 207 |

---

### Sample 11: vertical_eval_00010 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00010.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00010_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.488 |
| Dice | 0.656 |
| BF1@2px | 0.595 |
| SkF1@1px | 0.171 |
| ASSD | 2.402 |
| HD95 | 6.000 |
| X-Corr | 0.275 |
| Y-Corr | 0.315 |
| ΔComp | 238 |
| ΔEnd | 23 |
| ΔJunc | 7 |
| ΔEuler | 238 |

---

### Sample 12: vertical_eval_00011 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00011_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 13: vertical_eval_00012 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00012.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00012_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.865 |
| Dice | 0.928 |
| BF1@2px | 0.962 |
| SkF1@1px | 0.910 |
| ASSD | 0.798 |
| HD95 | 2.000 |
| X-Corr | 0.917 |
| Y-Corr | 0.345 |
| ΔComp | 381 |
| ΔEnd | 41 |
| ΔJunc | 12 |
| ΔEuler | 381 |

---

### Sample 14: vertical_eval_00013 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00013_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.473 |
| Dice | 0.642 |
| BF1@2px | 0.551 |
| SkF1@1px | 0.264 |
| ASSD | 2.836 |
| HD95 | 7.000 |
| X-Corr | 0.449 |
| Y-Corr | 0.719 |
| ΔComp | 397 |
| ΔEnd | 56 |
| ΔJunc | 1 |
| ΔEuler | 397 |

---

### Sample 15: vertical_eval_00014 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00014_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.326 |
| Dice | 0.492 |
| BF1@2px | 0.562 |
| SkF1@1px | 0.196 |
| ASSD | 3.167 |
| HD95 | 11.000 |
| X-Corr | 0.087 |
| Y-Corr | 0.550 |
| ΔComp | 322 |
| ΔEnd | 13 |
| ΔJunc | 4 |
| ΔEuler | 322 |

---

### Sample 16: vertical_eval_00015 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00015.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00015_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.810 |
| Dice | 0.895 |
| BF1@2px | 0.919 |
| SkF1@1px | 0.860 |
| ASSD | 1.460 |
| HD95 | 6.000 |
| X-Corr | 0.909 |
| Y-Corr | 0.815 |
| ΔComp | 365 |
| ΔEnd | 45 |
| ΔJunc | 4 |
| ΔEuler | 365 |

---

### Sample 17: vertical_eval_00016 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00016.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00016_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.620 |
| Dice | 0.765 |
| BF1@2px | 0.833 |
| SkF1@1px | 0.730 |
| ASSD | 2.023 |
| HD95 | 8.000 |
| X-Corr | 0.647 |
| Y-Corr | 0.683 |
| ΔComp | 308 |
| ΔEnd | 34 |
| ΔJunc | 13 |
| ΔEuler | 308 |

---

### Sample 18: vertical_eval_00017 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00017.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00017_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 19: vertical_eval_00018 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00018.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00018_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 20: vertical_eval_00019 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00019.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00019_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.490 |
| Dice | 0.658 |
| BF1@2px | 0.455 |
| SkF1@1px | 0.155 |
| ASSD | 2.681 |
| HD95 | 5.000 |
| X-Corr | 0.259 |
| Y-Corr | 0.300 |
| ΔComp | 253 |
| ΔEnd | 21 |
| ΔJunc | 7 |
| ΔEuler | 253 |

---

### Sample 21: vertical_eval_00020 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00020.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00020_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.787 |
| Dice | 0.881 |
| BF1@2px | 0.901 |
| SkF1@1px | 0.840 |
| ASSD | 1.413 |
| HD95 | 6.000 |
| X-Corr | 0.898 |
| Y-Corr | 0.648 |
| ΔComp | 443 |
| ΔEnd | 50 |
| ΔJunc | 8 |
| ΔEuler | 443 |

---

### Sample 22: vertical_eval_00021 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00021.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00021_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.322 |
| Dice | 0.487 |
| BF1@2px | 0.634 |
| SkF1@1px | 0.205 |
| ASSD | 2.371 |
| HD95 | 6.000 |
| X-Corr | 0.205 |
| Y-Corr | 0.610 |
| ΔComp | 414 |
| ΔEnd | 30 |
| ΔJunc | 5 |
| ΔEuler | 414 |

---

### Sample 23: vertical_eval_00022 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00022.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00022_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.240 |
| Dice | 0.387 |
| BF1@2px | 0.282 |
| SkF1@1px | 0.016 |
| ASSD | 6.274 |
| HD95 | 32.000 |
| X-Corr | 0.093 |
| Y-Corr | 0.922 |
| ΔComp | 401 |
| ΔEnd | 80 |
| ΔJunc | 16 |
| ΔEuler | 401 |

---

### Sample 24: vertical_eval_00023 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00023.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00023_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.266 |
| Dice | 0.420 |
| BF1@2px | 0.406 |
| SkF1@1px | 0.257 |
| ASSD | 4.071 |
| HD95 | 14.000 |
| X-Corr | 0.240 |
| Y-Corr | 0.698 |
| ΔComp | 440 |
| ΔEnd | 46 |
| ΔJunc | 0 |
| ΔEuler | 440 |

---

### Sample 25: vertical_eval_00024 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00024.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00024_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.833 |
| Dice | 0.909 |
| BF1@2px | 0.946 |
| SkF1@1px | 0.912 |
| ASSD | 1.160 |
| HD95 | 3.000 |
| X-Corr | 0.881 |
| Y-Corr | 0.796 |
| ΔComp | 297 |
| ΔEnd | 25 |
| ΔJunc | 19 |
| ΔEuler | 297 |

---

### Sample 26: vertical_eval_00025 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00025.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00025_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.202 |
| Dice | 0.336 |
| BF1@2px | 0.597 |
| SkF1@1px | 0.018 |
| ASSD | 2.785 |
| HD95 | 7.616 |
| X-Corr | -0.056 |
| Y-Corr | 0.591 |
| ΔComp | 352 |
| ΔEnd | 41 |
| ΔJunc | 20 |
| ΔEuler | 352 |

---

### Sample 27: vertical_eval_00026 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00026.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00026_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.180 |
| Dice | 0.305 |
| BF1@2px | 0.293 |
| SkF1@1px | 0.019 |
| ASSD | 7.544 |
| HD95 | 33.000 |
| X-Corr | -0.070 |
| Y-Corr | 0.513 |
| ΔComp | 420 |
| ΔEnd | 49 |
| ΔJunc | 14 |
| ΔEuler | 421 |

---

### Sample 28: vertical_eval_00027 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00027.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00027_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.356 |
| Dice | 0.525 |
| BF1@2px | 0.520 |
| SkF1@1px | 0.167 |
| ASSD | 3.279 |
| HD95 | 11.000 |
| X-Corr | 0.171 |
| Y-Corr | 0.181 |
| ΔComp | 302 |
| ΔEnd | 17 |
| ΔJunc | 4 |
| ΔEuler | 302 |

---

### Sample 29: vertical_eval_00028 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00028.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00028_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.433 |
| Dice | 0.604 |
| BF1@2px | 0.651 |
| SkF1@1px | 0.165 |
| ASSD | 2.235 |
| HD95 | 5.000 |
| X-Corr | 0.070 |
| Y-Corr | 0.869 |
| ΔComp | 241 |
| ΔEnd | 25 |
| ΔJunc | 7 |
| ΔEuler | 241 |

---

### Sample 30: vertical_eval_00029 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00029.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00029_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.367 |
| Dice | 0.537 |
| BF1@2px | 0.622 |
| SkF1@1px | 0.124 |
| ASSD | 2.703 |
| HD95 | 5.000 |
| X-Corr | 0.208 |
| Y-Corr | 0.925 |
| ΔComp | 343 |
| ΔEnd | 45 |
| ΔJunc | 4 |
| ΔEuler | 343 |

---

### Sample 31: vertical_eval_00030 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00030.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00030_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.803 |
| Dice | 0.891 |
| BF1@2px | 0.909 |
| SkF1@1px | 0.851 |
| ASSD | 1.382 |
| HD95 | 5.000 |
| X-Corr | 0.916 |
| Y-Corr | 0.819 |
| ΔComp | 401 |
| ΔEnd | 43 |
| ΔJunc | 4 |
| ΔEuler | 401 |

---

### Sample 32: vertical_eval_00031 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00031.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00031_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.181 |
| Dice | 0.306 |
| BF1@2px | 0.292 |
| SkF1@1px | 0.013 |
| ASSD | 6.539 |
| HD95 | 29.000 |
| X-Corr | 0.080 |
| Y-Corr | 0.716 |
| ΔComp | 517 |
| ΔEnd | 59 |
| ΔJunc | 4 |
| ΔEuler | 517 |

---

### Sample 33: vertical_eval_00032 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00032.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00032_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.663 |
| Dice | 0.797 |
| BF1@2px | 0.754 |
| SkF1@1px | 0.657 |
| ASSD | 4.302 |
| HD95 | 31.446 |
| X-Corr | 0.833 |
| Y-Corr | 0.664 |
| ΔComp | 504 |
| ΔEnd | 51 |
| ΔJunc | 4 |
| ΔEuler | 504 |

---

### Sample 34: vertical_eval_00033 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00033.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00033_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.537 |
| Dice | 0.699 |
| BF1@2px | 0.621 |
| SkF1@1px | 0.529 |
| ASSD | 2.300 |
| HD95 | 6.021 |
| X-Corr | 0.637 |
| Y-Corr | 0.941 |
| ΔComp | 420 |
| ΔEnd | 59 |
| ΔJunc | 4 |
| ΔEuler | 420 |

---

### Sample 35: vertical_eval_00034 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00034.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00034_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.274 |
| Dice | 0.431 |
| BF1@2px | 0.162 |
| SkF1@1px | 0.016 |
| ASSD | 4.963 |
| HD95 | 16.763 |
| X-Corr | 0.172 |
| Y-Corr | 0.412 |
| ΔComp | 399 |
| ΔEnd | 62 |
| ΔJunc | 7 |
| ΔEuler | 399 |

---

### Sample 36: vertical_eval_00035 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00035.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00035_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.899 |
| Dice | 0.947 |
| BF1@2px | 0.958 |
| SkF1@1px | 0.935 |
| ASSD | 0.550 |
| HD95 | 2.000 |
| X-Corr | 0.936 |
| Y-Corr | 0.369 |
| ΔComp | 300 |
| ΔEnd | 13 |
| ΔJunc | 4 |
| ΔEuler | 300 |

---

### Sample 37: vertical_eval_00036 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00036.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00036_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 38: vertical_eval_00037 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00037.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00037_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.673 |
| Dice | 0.805 |
| BF1@2px | 0.644 |
| SkF1@1px | 0.433 |
| ASSD | 2.292 |
| HD95 | 6.000 |
| X-Corr | 0.749 |
| Y-Corr | 0.828 |
| ΔComp | 419 |
| ΔEnd | 39 |
| ΔJunc | 4 |
| ΔEuler | 419 |

---

### Sample 39: vertical_eval_00038 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00038.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00038_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.506 |
| Dice | 0.672 |
| BF1@2px | 0.591 |
| SkF1@1px | 0.211 |
| ASSD | 2.218 |
| HD95 | 5.000 |
| X-Corr | 0.225 |
| Y-Corr | 0.097 |
| ΔComp | 267 |
| ΔEnd | 7 |
| ΔJunc | 0 |
| ΔEuler | 267 |

---

### Sample 40: vertical_eval_00039 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00039.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00039_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.210 |
| Dice | 0.347 |
| BF1@2px | 0.532 |
| SkF1@1px | 0.164 |
| ASSD | 2.928 |
| HD95 | 9.000 |
| X-Corr | 0.071 |
| Y-Corr | 0.841 |
| ΔComp | 439 |
| ΔEnd | 43 |
| ΔJunc | 12 |
| ΔEuler | 439 |

---

### Sample 41: vertical_eval_00040 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00040.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00040_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.000 |
| Dice | 0.000 |
| BF1@2px | 0.000 |
| SkF1@1px | 0.000 |
| ASSD | 0.000 |
| HD95 | 0.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.000 |
| ΔComp | 0 |
| ΔEnd | 0 |
| ΔJunc | 0 |
| ΔEuler | 0 |

---

### Sample 42: vertical_eval_00041 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00041.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00041_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.325 |
| Dice | 0.491 |
| BF1@2px | 0.591 |
| SkF1@1px | 0.201 |
| ASSD | 2.931 |
| HD95 | 10.000 |
| X-Corr | 0.145 |
| Y-Corr | 0.639 |
| ΔComp | 300 |
| ΔEnd | 40 |
| ΔJunc | 8 |
| ΔEuler | 300 |

---

### Sample 43: vertical_eval_00042 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00042.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00042_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.886 |
| Dice | 0.940 |
| BF1@2px | 0.946 |
| SkF1@1px | 0.892 |
| ASSD | 0.782 |
| HD95 | 3.000 |
| X-Corr | 0.938 |
| Y-Corr | 0.582 |
| ΔComp | 418 |
| ΔEnd | 41 |
| ΔJunc | 4 |
| ΔEuler | 418 |

---

### Sample 44: vertical_eval_00043 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00043.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00043_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.522 |
| Dice | 0.686 |
| BF1@2px | 0.591 |
| SkF1@1px | 0.259 |
| ASSD | 2.562 |
| HD95 | 6.000 |
| X-Corr | 0.487 |
| Y-Corr | 0.475 |
| ΔComp | 332 |
| ΔEnd | 43 |
| ΔJunc | 4 |
| ΔEuler | 332 |

---

### Sample 45: vertical_eval_00044 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00044.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00044_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.599 |
| Dice | 0.749 |
| BF1@2px | 0.822 |
| SkF1@1px | 0.286 |
| ASSD | 2.266 |
| HD95 | 10.000 |
| X-Corr | 0.600 |
| Y-Corr | 0.850 |
| ΔComp | 304 |
| ΔEnd | 37 |
| ΔJunc | 1 |
| ΔEuler | 303 |

---

### Sample 46: vertical_eval_00045 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00045.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00045_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.289 |
| Dice | 0.448 |
| BF1@2px | 0.610 |
| SkF1@1px | 0.115 |
| ASSD | 2.523 |
| HD95 | 7.211 |
| X-Corr | 0.042 |
| Y-Corr | 0.932 |
| ΔComp | 365 |
| ΔEnd | 32 |
| ΔJunc | 8 |
| ΔEuler | 365 |

---

### Sample 47: vertical_eval_00046 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00046.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00046_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.481 |
| Dice | 0.649 |
| BF1@2px | 0.631 |
| SkF1@1px | 0.331 |
| ASSD | 2.150 |
| HD95 | 5.000 |
| X-Corr | 0.184 |
| Y-Corr | 0.673 |
| ΔComp | 183 |
| ΔEnd | 24 |
| ΔJunc | 16 |
| ΔEuler | 183 |

---

### Sample 48: vertical_eval_00047 (VS)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00047.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00047_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.361 |
| Dice | 0.530 |
| BF1@2px | 0.422 |
| SkF1@1px | 0.256 |
| ASSD | 3.439 |
| HD95 | 9.000 |
| X-Corr | 0.285 |
| Y-Corr | 0.812 |
| ΔComp | 344 |
| ΔEnd | 46 |
| ΔJunc | 5 |
| ΔEuler | 344 |

---

### Sample 49: horizontal_eval_00000 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00000_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.889 |
| Dice | 0.941 |
| BF1@2px | 0.900 |
| SkF1@1px | 0.797 |
| ASSD | 1.921 |
| HD95 | 16.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.958 |
| ΔComp | 487 |
| ΔEnd | 36 |
| ΔJunc | 0 |
| ΔEuler | 487 |

---

### Sample 50: horizontal_eval_00001 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00001_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.430 |
| Dice | 0.601 |
| BF1@2px | 0.511 |
| SkF1@1px | 0.091 |
| ASSD | 2.370 |
| HD95 | 5.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.177 |
| ΔComp | 265 |
| ΔEnd | 14 |
| ΔJunc | 0 |
| ΔEuler | 265 |

---

### Sample 51: horizontal_eval_00002 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00002_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.903 |
| Dice | 0.949 |
| BF1@2px | 0.982 |
| SkF1@1px | 0.944 |
| ASSD | 0.602 |
| HD95 | 2.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.917 |
| ΔComp | 298 |
| ΔEnd | 24 |
| ΔJunc | 0 |
| ΔEuler | 298 |

---

### Sample 52: horizontal_eval_00003 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00003.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00003_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.793 |
| Dice | 0.885 |
| BF1@2px | 0.792 |
| SkF1@1px | 0.715 |
| ASSD | 2.291 |
| HD95 | 6.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.868 |
| ΔComp | 468 |
| ΔEnd | 31 |
| ΔJunc | 4 |
| ΔEuler | 468 |

---

### Sample 53: horizontal_eval_00004 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00004_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.903 |
| Dice | 0.949 |
| BF1@2px | 0.940 |
| SkF1@1px | 0.869 |
| ASSD | 1.032 |
| HD95 | 5.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.950 |
| ΔComp | 435 |
| ΔEnd | 26 |
| ΔJunc | 0 |
| ΔEuler | 435 |

---

### Sample 54: horizontal_eval_00005 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00005.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00005_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.887 |
| Dice | 0.940 |
| BF1@2px | 0.970 |
| SkF1@1px | 0.925 |
| ASSD | 0.859 |
| HD95 | 1.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.918 |
| ΔComp | 341 |
| ΔEnd | 26 |
| ΔJunc | 5 |
| ΔEuler | 341 |

---

### Sample 55: horizontal_eval_00006 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00006_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.437 |
| Dice | 0.608 |
| BF1@2px | 0.576 |
| SkF1@1px | 0.261 |
| ASSD | 3.017 |
| HD95 | 8.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.447 |
| ΔComp | 415 |
| ΔEnd | 48 |
| ΔJunc | 0 |
| ΔEuler | 415 |

---

### Sample 56: horizontal_eval_00007 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00007_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.889 |
| Dice | 0.941 |
| BF1@2px | 0.931 |
| SkF1@1px | 0.848 |
| ASSD | 1.906 |
| HD95 | 6.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.946 |
| ΔComp | 499 |
| ΔEnd | 42 |
| ΔJunc | 8 |
| ΔEuler | 499 |

---

### Sample 57: horizontal_eval_00008 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00008.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00008_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.890 |
| Dice | 0.942 |
| BF1@2px | 0.962 |
| SkF1@1px | 0.907 |
| ASSD | 0.761 |
| HD95 | 1.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.930 |
| ΔComp | 385 |
| ΔEnd | 22 |
| ΔJunc | 8 |
| ΔEuler | 385 |

---

### Sample 58: horizontal_eval_00009 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00009.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00009_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.911 |
| Dice | 0.953 |
| BF1@2px | 0.975 |
| SkF1@1px | 0.934 |
| ASSD | 0.550 |
| HD95 | 1.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.936 |
| ΔComp | 327 |
| ΔEnd | 30 |
| ΔJunc | 0 |
| ΔEuler | 327 |

---

### Sample 59: horizontal_eval_00010 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00010.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00010_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.639 |
| Dice | 0.780 |
| BF1@2px | 0.668 |
| SkF1@1px | 0.331 |
| ASSD | 3.798 |
| HD95 | 9.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.739 |
| ΔComp | 484 |
| ΔEnd | 33 |
| ΔJunc | 4 |
| ΔEuler | 484 |

---

### Sample 60: horizontal_eval_00011 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00011_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.792 |
| Dice | 0.884 |
| BF1@2px | 0.862 |
| SkF1@1px | 0.827 |
| ASSD | 1.430 |
| HD95 | 7.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.788 |
| ΔComp | 280 |
| ΔEnd | 14 |
| ΔJunc | 0 |
| ΔEuler | 280 |

---

### Sample 61: horizontal_eval_00012 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00012.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00012_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.270 |
| Dice | 0.425 |
| BF1@2px | 0.540 |
| SkF1@1px | 0.097 |
| ASSD | 2.387 |
| HD95 | 6.000 |
| X-Corr | 0.000 |
| Y-Corr | -0.118 |
| ΔComp | 257 |
| ΔEnd | 28 |
| ΔJunc | 13 |
| ΔEuler | 257 |

---

### Sample 62: horizontal_eval_00013 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00013_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.324 |
| Dice | 0.489 |
| BF1@2px | 0.535 |
| SkF1@1px | 0.095 |
| ASSD | 2.503 |
| HD95 | 6.000 |
| X-Corr | 0.000 |
| Y-Corr | 0.017 |
| ΔComp | 311 |
| ΔEnd | 19 |
| ΔJunc | 4 |
| ΔEuler | 311 |

---

### Sample 63: horizontal_eval_00014 (HL)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00014_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.339 |
| Dice | 0.506 |
| BF1@2px | 0.609 |
| SkF1@1px | 0.093 |
| ASSD | 2.271 |
| HD95 | 5.099 |
| X-Corr | 0.000 |
| Y-Corr | -0.014 |
| ΔComp | 291 |
| ΔEnd | 25 |
| ΔJunc | 12 |
| ΔEuler | 291 |

---

### Sample 64: manhattan_eval_00000 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00000_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.390 |
| Dice | 0.561 |
| BF1@2px | 0.349 |
| SkF1@1px | 0.117 |
| ASSD | 4.097 |
| HD95 | 10.050 |
| X-Corr | 0.516 |
| Y-Corr | 0.328 |
| ΔComp | 296 |
| ΔEnd | 32 |
| ΔJunc | 28 |
| ΔEuler | 297 |

---

### Sample 65: manhattan_eval_00001 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00001_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.464 |
| Dice | 0.634 |
| BF1@2px | 0.468 |
| SkF1@1px | 0.214 |
| ASSD | 3.202 |
| HD95 | 8.000 |
| X-Corr | 0.516 |
| Y-Corr | 0.355 |
| ΔComp | 222 |
| ΔEnd | 21 |
| ΔJunc | 6 |
| ΔEuler | 222 |

---

### Sample 66: manhattan_eval_00002 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00002_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.463 |
| Dice | 0.633 |
| BF1@2px | 0.366 |
| SkF1@1px | 0.158 |
| ASSD | 4.680 |
| HD95 | 13.000 |
| X-Corr | 0.130 |
| Y-Corr | 0.400 |
| ΔComp | 328 |
| ΔEnd | 24 |
| ΔJunc | 90 |
| ΔEuler | 328 |

---

### Sample 67: manhattan_eval_00003 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00003.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00003_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.566 |
| Dice | 0.722 |
| BF1@2px | 0.552 |
| SkF1@1px | 0.370 |
| ASSD | 2.716 |
| HD95 | 8.000 |
| X-Corr | 0.713 |
| Y-Corr | 0.585 |
| ΔComp | 278 |
| ΔEnd | 10 |
| ΔJunc | 15 |
| ΔEuler | 278 |

---

### Sample 68: manhattan_eval_00004 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00004_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.435 |
| Dice | 0.606 |
| BF1@2px | 0.405 |
| SkF1@1px | 0.155 |
| ASSD | 3.981 |
| HD95 | 14.000 |
| X-Corr | 0.581 |
| Y-Corr | 0.230 |
| ΔComp | 289 |
| ΔEnd | 19 |
| ΔJunc | 7 |
| ΔEuler | 288 |

---

### Sample 69: manhattan_eval_00005 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00005.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00005_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.462 |
| Dice | 0.632 |
| BF1@2px | 0.530 |
| SkF1@1px | 0.445 |
| ASSD | 3.604 |
| HD95 | 14.000 |
| X-Corr | 0.387 |
| Y-Corr | 0.598 |
| ΔComp | 387 |
| ΔEnd | 26 |
| ΔJunc | 13 |
| ΔEuler | 386 |

---

### Sample 70: manhattan_eval_00006 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00006_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.351 |
| Dice | 0.520 |
| BF1@2px | 0.406 |
| SkF1@1px | 0.220 |
| ASSD | 4.134 |
| HD95 | 14.000 |
| X-Corr | 0.378 |
| Y-Corr | 0.332 |
| ΔComp | 351 |
| ΔEnd | 19 |
| ΔJunc | 1 |
| ΔEuler | 352 |

---

### Sample 71: manhattan_eval_00007 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00007_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.456 |
| Dice | 0.627 |
| BF1@2px | 0.417 |
| SkF1@1px | 0.140 |
| ASSD | 3.687 |
| HD95 | 9.000 |
| X-Corr | 0.714 |
| Y-Corr | 0.247 |
| ΔComp | 270 |
| ΔEnd | 29 |
| ΔJunc | 22 |
| ΔEuler | 270 |

---

### Sample 72: manhattan_eval_00008 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00008.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00008_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.372 |
| Dice | 0.542 |
| BF1@2px | 0.567 |
| SkF1@1px | 0.170 |
| ASSD | 3.262 |
| HD95 | 10.000 |
| X-Corr | 0.495 |
| Y-Corr | 0.138 |
| ΔComp | 324 |
| ΔEnd | 29 |
| ΔJunc | 9 |
| ΔEuler | 323 |

---

### Sample 73: manhattan_eval_00009 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00009.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00009_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.647 |
| Dice | 0.786 |
| BF1@2px | 0.795 |
| SkF1@1px | 0.735 |
| ASSD | 2.529 |
| HD95 | 12.000 |
| X-Corr | 0.728 |
| Y-Corr | 0.893 |
| ΔComp | 355 |
| ΔEnd | 25 |
| ΔJunc | 5 |
| ΔEuler | 355 |

---

### Sample 74: manhattan_eval_00010 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00010.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00010_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.427 |
| Dice | 0.598 |
| BF1@2px | 0.362 |
| SkF1@1px | 0.123 |
| ASSD | 4.509 |
| HD95 | 14.000 |
| X-Corr | 0.761 |
| Y-Corr | 0.449 |
| ΔComp | 306 |
| ΔEnd | 18 |
| ΔJunc | 12 |
| ΔEuler | 306 |

---

### Sample 75: manhattan_eval_00011 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00011_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.550 |
| Dice | 0.710 |
| BF1@2px | 0.568 |
| SkF1@1px | 0.220 |
| ASSD | 2.976 |
| HD95 | 8.000 |
| X-Corr | 0.442 |
| Y-Corr | 0.547 |
| ΔComp | 260 |
| ΔEnd | 28 |
| ΔJunc | 39 |
| ΔEuler | 259 |

---

### Sample 76: manhattan_eval_00012 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00012.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00012_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.559 |
| Dice | 0.717 |
| BF1@2px | 0.470 |
| SkF1@1px | 0.329 |
| ASSD | 2.616 |
| HD95 | 5.000 |
| X-Corr | 0.406 |
| Y-Corr | 0.555 |
| ΔComp | 282 |
| ΔEnd | 10 |
| ΔJunc | 3 |
| ΔEuler | 282 |

---

### Sample 77: manhattan_eval_00013 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00013_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.285 |
| Dice | 0.444 |
| BF1@2px | 0.438 |
| SkF1@1px | 0.158 |
| ASSD | 4.768 |
| HD95 | 18.385 |
| X-Corr | 0.027 |
| Y-Corr | 0.209 |
| ΔComp | 362 |
| ΔEnd | 16 |
| ΔJunc | 10 |
| ΔEuler | 363 |

---

### Sample 78: manhattan_eval_00014 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00014_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.456 |
| Dice | 0.626 |
| BF1@2px | 0.506 |
| SkF1@1px | 0.262 |
| ASSD | 3.871 |
| HD95 | 12.000 |
| X-Corr | 0.617 |
| Y-Corr | 0.550 |
| ΔComp | 350 |
| ΔEnd | 21 |
| ΔJunc | 18 |
| ΔEuler | 350 |

---

### Sample 79: manhattan_eval_00015 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00015.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00015_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.457 |
| Dice | 0.627 |
| BF1@2px | 0.407 |
| SkF1@1px | 0.223 |
| ASSD | 3.789 |
| HD95 | 11.000 |
| X-Corr | 0.517 |
| Y-Corr | 0.345 |
| ΔComp | 293 |
| ΔEnd | 13 |
| ΔJunc | 24 |
| ΔEuler | 293 |

---

### Sample 80: manhattan_eval_00016 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00016.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00016_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.636 |
| Dice | 0.778 |
| BF1@2px | 0.577 |
| SkF1@1px | 0.360 |
| ASSD | 3.340 |
| HD95 | 11.683 |
| X-Corr | 0.460 |
| Y-Corr | 0.569 |
| ΔComp | 183 |
| ΔEnd | 8 |
| ΔJunc | 20 |
| ΔEuler | 183 |

---

### Sample 81: manhattan_eval_00017 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00017.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00017_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.454 |
| Dice | 0.625 |
| BF1@2px | 0.428 |
| SkF1@1px | 0.151 |
| ASSD | 3.681 |
| HD95 | 10.770 |
| X-Corr | 0.096 |
| Y-Corr | 0.202 |
| ΔComp | 274 |
| ΔEnd | 23 |
| ΔJunc | 31 |
| ΔEuler | 274 |

---

### Sample 82: manhattan_eval_00018 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00018.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00018_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.654 |
| Dice | 0.790 |
| BF1@2px | 0.786 |
| SkF1@1px | 0.733 |
| ASSD | 1.935 |
| HD95 | 8.062 |
| X-Corr | 0.620 |
| Y-Corr | 0.848 |
| ΔComp | 244 |
| ΔEnd | 33 |
| ΔJunc | 39 |
| ΔEuler | 244 |

---

### Sample 83: manhattan_eval_00019 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00019.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00019_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.487 |
| Dice | 0.655 |
| BF1@2px | 0.451 |
| SkF1@1px | 0.174 |
| ASSD | 3.412 |
| HD95 | 11.000 |
| X-Corr | 0.780 |
| Y-Corr | 0.498 |
| ΔComp | 359 |
| ΔEnd | 27 |
| ΔJunc | 17 |
| ΔEuler | 358 |

---

### Sample 84: manhattan_eval_00020 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00020.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00020_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.371 |
| Dice | 0.541 |
| BF1@2px | 0.474 |
| SkF1@1px | 0.093 |
| ASSD | 3.886 |
| HD95 | 11.000 |
| X-Corr | 0.421 |
| Y-Corr | 0.269 |
| ΔComp | 316 |
| ΔEnd | 20 |
| ΔJunc | 22 |
| ΔEuler | 316 |

---

### Sample 85: manhattan_eval_00021 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00021.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00021_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.322 |
| Dice | 0.487 |
| BF1@2px | 0.458 |
| SkF1@1px | 0.195 |
| ASSD | 3.593 |
| HD95 | 11.000 |
| X-Corr | 0.140 |
| Y-Corr | 0.166 |
| ΔComp | 351 |
| ΔEnd | 16 |
| ΔJunc | 8 |
| ΔEuler | 352 |

---

### Sample 86: manhattan_eval_00022 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00022.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00022_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.314 |
| Dice | 0.478 |
| BF1@2px | 0.385 |
| SkF1@1px | 0.205 |
| ASSD | 4.679 |
| HD95 | 16.000 |
| X-Corr | 0.715 |
| Y-Corr | 0.187 |
| ΔComp | 358 |
| ΔEnd | 29 |
| ΔJunc | 31 |
| ΔEuler | 356 |

---

### Sample 87: manhattan_eval_00023 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00023.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00023_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.418 |
| Dice | 0.589 |
| BF1@2px | 0.518 |
| SkF1@1px | 0.325 |
| ASSD | 3.555 |
| HD95 | 12.000 |
| X-Corr | 0.497 |
| Y-Corr | 0.415 |
| ΔComp | 341 |
| ΔEnd | 23 |
| ΔJunc | 19 |
| ΔEuler | 340 |

---

### Sample 88: manhattan_eval_00024 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00024.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00024_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.443 |
| Dice | 0.614 |
| BF1@2px | 0.470 |
| SkF1@1px | 0.220 |
| ASSD | 3.353 |
| HD95 | 10.000 |
| X-Corr | 0.629 |
| Y-Corr | 0.403 |
| ΔComp | 312 |
| ΔEnd | 3 |
| ΔJunc | 20 |
| ΔEuler | 311 |

---

### Sample 89: manhattan_eval_00025 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00025.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00025_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.487 |
| Dice | 0.655 |
| BF1@2px | 0.538 |
| SkF1@1px | 0.420 |
| ASSD | 3.883 |
| HD95 | 12.000 |
| X-Corr | 0.436 |
| Y-Corr | 0.561 |
| ΔComp | 233 |
| ΔEnd | 9 |
| ΔJunc | 14 |
| ΔEuler | 233 |

---

### Sample 90: manhattan_eval_00026 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00026.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00026_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.363 |
| Dice | 0.532 |
| BF1@2px | 0.476 |
| SkF1@1px | 0.159 |
| ASSD | 3.317 |
| HD95 | 10.000 |
| X-Corr | 0.275 |
| Y-Corr | 0.216 |
| ΔComp | 278 |
| ΔEnd | 20 |
| ΔJunc | 1 |
| ΔEuler | 279 |

---

### Sample 91: manhattan_eval_00027 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00027.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00027_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.471 |
| Dice | 0.640 |
| BF1@2px | 0.519 |
| SkF1@1px | 0.367 |
| ASSD | 3.751 |
| HD95 | 12.000 |
| X-Corr | 0.391 |
| Y-Corr | 0.786 |
| ΔComp | 293 |
| ΔEnd | 15 |
| ΔJunc | 6 |
| ΔEuler | 295 |

---

### Sample 92: manhattan_eval_00028 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00028.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00028_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.587 |
| Dice | 0.740 |
| BF1@2px | 0.418 |
| SkF1@1px | 0.198 |
| ASSD | 4.115 |
| HD95 | 14.000 |
| X-Corr | 0.735 |
| Y-Corr | 0.625 |
| ΔComp | 254 |
| ΔEnd | 16 |
| ΔJunc | 56 |
| ΔEuler | 253 |

---

### Sample 93: manhattan_eval_00029 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00029.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00029_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.310 |
| Dice | 0.473 |
| BF1@2px | 0.432 |
| SkF1@1px | 0.204 |
| ASSD | 4.304 |
| HD95 | 15.000 |
| X-Corr | 0.399 |
| Y-Corr | 0.296 |
| ΔComp | 363 |
| ΔEnd | 12 |
| ΔJunc | 9 |
| ΔEuler | 362 |

---

### Sample 94: manhattan_eval_00030 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00030.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00030_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.394 |
| Dice | 0.565 |
| BF1@2px | 0.473 |
| SkF1@1px | 0.168 |
| ASSD | 3.522 |
| HD95 | 10.000 |
| X-Corr | 0.800 |
| Y-Corr | 0.343 |
| ΔComp | 369 |
| ΔEnd | 34 |
| ΔJunc | 22 |
| ΔEuler | 370 |

---

### Sample 95: manhattan_eval_00031 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00031.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00031_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.472 |
| Dice | 0.641 |
| BF1@2px | 0.471 |
| SkF1@1px | 0.211 |
| ASSD | 3.190 |
| HD95 | 9.000 |
| X-Corr | 0.299 |
| Y-Corr | 0.269 |
| ΔComp | 269 |
| ΔEnd | 13 |
| ΔJunc | 26 |
| ΔEuler | 269 |

---

### Sample 96: manhattan_eval_00032 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00032.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00032_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.304 |
| Dice | 0.466 |
| BF1@2px | 0.423 |
| SkF1@1px | 0.143 |
| ASSD | 4.221 |
| HD95 | 12.042 |
| X-Corr | 0.397 |
| Y-Corr | 0.142 |
| ΔComp | 415 |
| ΔEnd | 11 |
| ΔJunc | 2 |
| ΔEuler | 415 |

---

### Sample 97: manhattan_eval_00033 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00033.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00033_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.351 |
| Dice | 0.520 |
| BF1@2px | 0.539 |
| SkF1@1px | 0.102 |
| ASSD | 3.329 |
| HD95 | 9.487 |
| X-Corr | 0.414 |
| Y-Corr | 0.252 |
| ΔComp | 355 |
| ΔEnd | 36 |
| ΔJunc | 24 |
| ΔEuler | 355 |

---

### Sample 98: manhattan_eval_00034 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00034.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00034_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.525 |
| Dice | 0.688 |
| BF1@2px | 0.657 |
| SkF1@1px | 0.602 |
| ASSD | 2.741 |
| HD95 | 10.000 |
| X-Corr | 0.605 |
| Y-Corr | 0.788 |
| ΔComp | 388 |
| ΔEnd | 37 |
| ΔJunc | 3 |
| ΔEuler | 387 |

---

### Sample 99: manhattan_eval_00035 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00035.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00035_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.405 |
| Dice | 0.576 |
| BF1@2px | 0.411 |
| SkF1@1px | 0.232 |
| ASSD | 4.028 |
| HD95 | 12.337 |
| X-Corr | 0.278 |
| Y-Corr | 0.435 |
| ΔComp | 344 |
| ΔEnd | 27 |
| ΔJunc | 4 |
| ΔEuler | 343 |

---

### Sample 100: manhattan_eval_00036 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00036.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00036_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.421 |
| Dice | 0.592 |
| BF1@2px | 0.411 |
| SkF1@1px | 0.198 |
| ASSD | 4.329 |
| HD95 | 13.000 |
| X-Corr | 0.672 |
| Y-Corr | 0.462 |
| ΔComp | 293 |
| ΔEnd | 8 |
| ΔJunc | 19 |
| ΔEuler | 294 |

---

### Sample 101: manhattan_eval_00037 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00037.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00037_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.445 |
| Dice | 0.616 |
| BF1@2px | 0.544 |
| SkF1@1px | 0.455 |
| ASSD | 3.748 |
| HD95 | 15.000 |
| X-Corr | 0.661 |
| Y-Corr | 0.553 |
| ΔComp | 381 |
| ΔEnd | 19 |
| ΔJunc | 16 |
| ΔEuler | 380 |

---

### Sample 102: manhattan_eval_00038 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00038.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00038_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.532 |
| Dice | 0.695 |
| BF1@2px | 0.640 |
| SkF1@1px | 0.474 |
| ASSD | 2.841 |
| HD95 | 10.000 |
| X-Corr | 0.225 |
| Y-Corr | 0.576 |
| ΔComp | 254 |
| ΔEnd | 17 |
| ΔJunc | 19 |
| ΔEuler | 254 |

---

### Sample 103: manhattan_eval_00039 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00039.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00039_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.403 |
| Dice | 0.575 |
| BF1@2px | 0.479 |
| SkF1@1px | 0.187 |
| ASSD | 3.538 |
| HD95 | 10.000 |
| X-Corr | -0.124 |
| Y-Corr | 0.201 |
| ΔComp | 239 |
| ΔEnd | 27 |
| ΔJunc | 47 |
| ΔEuler | 239 |

---

### Sample 104: manhattan_eval_00040 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00040.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00040_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.547 |
| Dice | 0.707 |
| BF1@2px | 0.486 |
| SkF1@1px | 0.296 |
| ASSD | 3.234 |
| HD95 | 10.000 |
| X-Corr | 0.556 |
| Y-Corr | 0.427 |
| ΔComp | 261 |
| ΔEnd | 20 |
| ΔJunc | 31 |
| ΔEuler | 261 |

---

### Sample 105: manhattan_eval_00041 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00041.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00041_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.383 |
| Dice | 0.554 |
| BF1@2px | 0.454 |
| SkF1@1px | 0.217 |
| ASSD | 3.280 |
| HD95 | 8.000 |
| X-Corr | 0.658 |
| Y-Corr | 0.312 |
| ΔComp | 298 |
| ΔEnd | 22 |
| ΔJunc | 42 |
| ΔEuler | 298 |

---

### Sample 106: manhattan_eval_00042 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00042.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00042_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.521 |
| Dice | 0.685 |
| BF1@2px | 0.584 |
| SkF1@1px | 0.256 |
| ASSD | 3.066 |
| HD95 | 11.207 |
| X-Corr | 0.568 |
| Y-Corr | 0.461 |
| ΔComp | 181 |
| ΔEnd | 8 |
| ΔJunc | 57 |
| ΔEuler | 179 |

---

### Sample 107: manhattan_eval_00043 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00043.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00043_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.417 |
| Dice | 0.589 |
| BF1@2px | 0.525 |
| SkF1@1px | 0.489 |
| ASSD | 4.747 |
| HD95 | 22.000 |
| X-Corr | 0.555 |
| Y-Corr | 0.758 |
| ΔComp | 378 |
| ΔEnd | 29 |
| ΔJunc | 21 |
| ΔEuler | 377 |

---

### Sample 108: manhattan_eval_00044 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00044.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00044_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.435 |
| Dice | 0.607 |
| BF1@2px | 0.533 |
| SkF1@1px | 0.450 |
| ASSD | 3.714 |
| HD95 | 13.000 |
| X-Corr | 0.303 |
| Y-Corr | 0.609 |
| ΔComp | 291 |
| ΔEnd | 21 |
| ΔJunc | 33 |
| ΔEuler | 291 |

---

### Sample 109: manhattan_eval_00045 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00045.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00045_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.568 |
| Dice | 0.724 |
| BF1@2px | 0.776 |
| SkF1@1px | 0.696 |
| ASSD | 1.842 |
| HD95 | 7.000 |
| X-Corr | -0.105 |
| Y-Corr | 0.686 |
| ΔComp | 259 |
| ΔEnd | 21 |
| ΔJunc | 57 |
| ΔEuler | 258 |

---

### Sample 110: manhattan_eval_00046 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00046.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00046_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.220 |
| Dice | 0.361 |
| BF1@2px | 0.350 |
| SkF1@1px | 0.053 |
| ASSD | 4.509 |
| HD95 | 14.223 |
| X-Corr | 0.633 |
| Y-Corr | -0.103 |
| ΔComp | 365 |
| ΔEnd | 24 |
| ΔJunc | 14 |
| ΔEuler | 364 |

---

### Sample 111: manhattan_eval_00047 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00047.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00047_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.513 |
| Dice | 0.678 |
| BF1@2px | 0.515 |
| SkF1@1px | 0.160 |
| ASSD | 3.966 |
| HD95 | 14.000 |
| X-Corr | 0.524 |
| Y-Corr | 0.522 |
| ΔComp | 256 |
| ΔEnd | 25 |
| ΔJunc | 17 |
| ΔEuler | 256 |

---

### Sample 112: manhattan_eval_00048 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00048.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00048_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.467 |
| Dice | 0.636 |
| BF1@2px | 0.582 |
| SkF1@1px | 0.411 |
| ASSD | 2.726 |
| HD95 | 9.000 |
| X-Corr | 0.606 |
| Y-Corr | 0.490 |
| ΔComp | 336 |
| ΔEnd | 37 |
| ΔJunc | 4 |
| ΔEuler | 336 |

---

### Sample 113: manhattan_eval_00049 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00049.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00049_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.557 |
| Dice | 0.716 |
| BF1@2px | 0.642 |
| SkF1@1px | 0.235 |
| ASSD | 2.736 |
| HD95 | 10.000 |
| X-Corr | 0.594 |
| Y-Corr | 0.490 |
| ΔComp | 243 |
| ΔEnd | 5 |
| ΔJunc | 29 |
| ΔEuler | 244 |

---

### Sample 114: manhattan_eval_00050 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00050.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00050_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.469 |
| Dice | 0.638 |
| BF1@2px | 0.561 |
| SkF1@1px | 0.427 |
| ASSD | 2.984 |
| HD95 | 10.000 |
| X-Corr | 0.589 |
| Y-Corr | 0.615 |
| ΔComp | 303 |
| ΔEnd | 13 |
| ΔJunc | 7 |
| ΔEuler | 304 |

---

### Sample 115: manhattan_eval_00051 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00051.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00051_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.298 |
| Dice | 0.459 |
| BF1@2px | 0.393 |
| SkF1@1px | 0.087 |
| ASSD | 4.490 |
| HD95 | 14.731 |
| X-Corr | 0.591 |
| Y-Corr | 0.166 |
| ΔComp | 426 |
| ΔEnd | 31 |
| ΔJunc | 1 |
| ΔEuler | 425 |

---

### Sample 116: manhattan_eval_00052 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00052.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00052_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.338 |
| Dice | 0.505 |
| BF1@2px | 0.325 |
| SkF1@1px | 0.131 |
| ASSD | 5.277 |
| HD95 | 19.000 |
| X-Corr | 0.476 |
| Y-Corr | 0.232 |
| ΔComp | 373 |
| ΔEnd | 38 |
| ΔJunc | 26 |
| ΔEuler | 373 |

---

### Sample 117: manhattan_eval_00053 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00053.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00053_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.378 |
| Dice | 0.548 |
| BF1@2px | 0.389 |
| SkF1@1px | 0.135 |
| ASSD | 4.109 |
| HD95 | 13.342 |
| X-Corr | 0.660 |
| Y-Corr | 0.383 |
| ΔComp | 345 |
| ΔEnd | 28 |
| ΔJunc | 18 |
| ΔEuler | 345 |

---

### Sample 118: manhattan_eval_00054 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00054.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00054_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.410 |
| Dice | 0.581 |
| BF1@2px | 0.446 |
| SkF1@1px | 0.281 |
| ASSD | 3.605 |
| HD95 | 13.000 |
| X-Corr | 0.151 |
| Y-Corr | 0.367 |
| ΔComp | 302 |
| ΔEnd | 22 |
| ΔJunc | 92 |
| ΔEuler | 302 |

---

### Sample 119: manhattan_eval_00055 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00055.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00055_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.480 |
| Dice | 0.649 |
| BF1@2px | 0.485 |
| SkF1@1px | 0.280 |
| ASSD | 2.793 |
| HD95 | 6.000 |
| X-Corr | 0.711 |
| Y-Corr | 0.443 |
| ΔComp | 336 |
| ΔEnd | 23 |
| ΔJunc | 9 |
| ΔEuler | 334 |

---

### Sample 120: manhattan_eval_00056 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00056.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00056_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.472 |
| Dice | 0.641 |
| BF1@2px | 0.392 |
| SkF1@1px | 0.214 |
| ASSD | 3.771 |
| HD95 | 11.000 |
| X-Corr | 0.367 |
| Y-Corr | 0.450 |
| ΔComp | 300 |
| ΔEnd | 29 |
| ΔJunc | 31 |
| ΔEuler | 300 |

---

### Sample 121: manhattan_eval_00057 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00057.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00057_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.367 |
| Dice | 0.537 |
| BF1@2px | 0.517 |
| SkF1@1px | 0.106 |
| ASSD | 4.574 |
| HD95 | 18.000 |
| X-Corr | 0.625 |
| Y-Corr | 0.362 |
| ΔComp | 357 |
| ΔEnd | 23 |
| ΔJunc | 26 |
| ΔEuler | 357 |

---

### Sample 122: manhattan_eval_00058 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00058.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00058_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.527 |
| Dice | 0.690 |
| BF1@2px | 0.559 |
| SkF1@1px | 0.359 |
| ASSD | 2.946 |
| HD95 | 9.000 |
| X-Corr | 0.426 |
| Y-Corr | 0.620 |
| ΔComp | 245 |
| ΔEnd | 16 |
| ΔJunc | 28 |
| ΔEuler | 245 |

---

### Sample 123: manhattan_eval_00059 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00059.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00059_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.493 |
| Dice | 0.660 |
| BF1@2px | 0.587 |
| SkF1@1px | 0.502 |
| ASSD | 3.147 |
| HD95 | 13.000 |
| X-Corr | 0.290 |
| Y-Corr | 0.546 |
| ΔComp | 320 |
| ΔEnd | 21 |
| ΔJunc | 28 |
| ΔEuler | 321 |

---

### Sample 124: manhattan_eval_00060 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00060.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00060_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.561 |
| Dice | 0.718 |
| BF1@2px | 0.479 |
| SkF1@1px | 0.207 |
| ASSD | 3.604 |
| HD95 | 10.000 |
| X-Corr | 0.032 |
| Y-Corr | 0.591 |
| ΔComp | 303 |
| ΔEnd | 23 |
| ΔJunc | 87 |
| ΔEuler | 303 |

---

### Sample 125: manhattan_eval_00061 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00061.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00061_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.574 |
| Dice | 0.729 |
| BF1@2px | 0.406 |
| SkF1@1px | 0.268 |
| ASSD | 4.394 |
| HD95 | 18.000 |
| X-Corr | 0.781 |
| Y-Corr | 0.513 |
| ΔComp | 238 |
| ΔEnd | 27 |
| ΔJunc | 44 |
| ΔEuler | 237 |

---

### Sample 126: manhattan_eval_00062 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00062.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00062_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.381 |
| Dice | 0.552 |
| BF1@2px | 0.358 |
| SkF1@1px | 0.155 |
| ASSD | 3.998 |
| HD95 | 11.000 |
| X-Corr | 0.523 |
| Y-Corr | 0.288 |
| ΔComp | 315 |
| ΔEnd | 29 |
| ΔJunc | 29 |
| ΔEuler | 314 |

---

### Sample 127: manhattan_eval_00063 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00063.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00063_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.446 |
| Dice | 0.616 |
| BF1@2px | 0.480 |
| SkF1@1px | 0.130 |
| ASSD | 3.425 |
| HD95 | 10.000 |
| X-Corr | 0.614 |
| Y-Corr | 0.344 |
| ΔComp | 231 |
| ΔEnd | 10 |
| ΔJunc | 61 |
| ΔEuler | 232 |

---

### Sample 128: manhattan_eval_00064 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00064.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00064_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.397 |
| Dice | 0.568 |
| BF1@2px | 0.459 |
| SkF1@1px | 0.199 |
| ASSD | 3.621 |
| HD95 | 9.000 |
| X-Corr | 0.446 |
| Y-Corr | 0.283 |
| ΔComp | 357 |
| ΔEnd | 26 |
| ΔJunc | 4 |
| ΔEuler | 357 |

---

### Sample 129: manhattan_eval_00065 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00065.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00065_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.551 |
| Dice | 0.710 |
| BF1@2px | 0.468 |
| SkF1@1px | 0.346 |
| ASSD | 3.506 |
| HD95 | 11.610 |
| X-Corr | 0.339 |
| Y-Corr | 0.340 |
| ΔComp | 256 |
| ΔEnd | 15 |
| ΔJunc | 15 |
| ΔEuler | 256 |

---

### Sample 130: manhattan_eval_00066 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00066.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00066_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.365 |
| Dice | 0.535 |
| BF1@2px | 0.360 |
| SkF1@1px | 0.112 |
| ASSD | 4.880 |
| HD95 | 17.000 |
| X-Corr | 0.835 |
| Y-Corr | 0.349 |
| ΔComp | 373 |
| ΔEnd | 38 |
| ΔJunc | 3 |
| ΔEuler | 374 |

---

### Sample 131: manhattan_eval_00067 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00067.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00067_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.358 |
| Dice | 0.527 |
| BF1@2px | 0.356 |
| SkF1@1px | 0.092 |
| ASSD | 4.233 |
| HD95 | 12.000 |
| X-Corr | 0.505 |
| Y-Corr | 0.330 |
| ΔComp | 317 |
| ΔEnd | 24 |
| ΔJunc | 3 |
| ΔEuler | 318 |

---

### Sample 132: manhattan_eval_00068 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00068.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00068_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.557 |
| Dice | 0.716 |
| BF1@2px | 0.632 |
| SkF1@1px | 0.452 |
| ASSD | 3.116 |
| HD95 | 12.000 |
| X-Corr | 0.572 |
| Y-Corr | 0.721 |
| ΔComp | 301 |
| ΔEnd | 22 |
| ΔJunc | 52 |
| ΔEuler | 302 |

---

### Sample 133: manhattan_eval_00069 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00069.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00069_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.603 |
| Dice | 0.752 |
| BF1@2px | 0.671 |
| SkF1@1px | 0.514 |
| ASSD | 2.642 |
| HD95 | 10.000 |
| X-Corr | 0.826 |
| Y-Corr | 0.599 |
| ΔComp | 261 |
| ΔEnd | 12 |
| ΔJunc | 35 |
| ΔEuler | 260 |

---

### Sample 134: manhattan_eval_00070 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00070.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00070_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.465 |
| Dice | 0.635 |
| BF1@2px | 0.392 |
| SkF1@1px | 0.177 |
| ASSD | 3.838 |
| HD95 | 12.000 |
| X-Corr | 0.134 |
| Y-Corr | 0.370 |
| ΔComp | 296 |
| ΔEnd | 24 |
| ΔJunc | 34 |
| ΔEuler | 297 |

---

### Sample 135: manhattan_eval_00071 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00071.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00071_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.534 |
| Dice | 0.696 |
| BF1@2px | 0.522 |
| SkF1@1px | 0.420 |
| ASSD | 3.783 |
| HD95 | 13.000 |
| X-Corr | 0.445 |
| Y-Corr | 0.427 |
| ΔComp | 280 |
| ΔEnd | 21 |
| ΔJunc | 101 |
| ΔEuler | 280 |

---

### Sample 136: manhattan_eval_00072 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00072.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00072_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.552 |
| Dice | 0.712 |
| BF1@2px | 0.677 |
| SkF1@1px | 0.468 |
| ASSD | 2.697 |
| HD95 | 11.000 |
| X-Corr | 0.047 |
| Y-Corr | 0.759 |
| ΔComp | 263 |
| ΔEnd | 39 |
| ΔJunc | 41 |
| ΔEuler | 263 |

---

### Sample 137: manhattan_eval_00073 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00073.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00073_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.592 |
| Dice | 0.744 |
| BF1@2px | 0.706 |
| SkF1@1px | 0.677 |
| ASSD | 2.921 |
| HD95 | 12.000 |
| X-Corr | 0.672 |
| Y-Corr | 0.857 |
| ΔComp | 363 |
| ΔEnd | 19 |
| ΔJunc | 7 |
| ΔEuler | 362 |

---

### Sample 138: manhattan_eval_00074 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00074.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00074_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.432 |
| Dice | 0.603 |
| BF1@2px | 0.502 |
| SkF1@1px | 0.237 |
| ASSD | 3.413 |
| HD95 | 11.000 |
| X-Corr | -0.012 |
| Y-Corr | 0.371 |
| ΔComp | 263 |
| ΔEnd | 29 |
| ΔJunc | 8 |
| ΔEuler | 262 |

---

### Sample 139: manhattan_eval_00075 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00075.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00075_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.293 |
| Dice | 0.453 |
| BF1@2px | 0.384 |
| SkF1@1px | 0.154 |
| ASSD | 4.035 |
| HD95 | 13.000 |
| X-Corr | 0.583 |
| Y-Corr | -0.115 |
| ΔComp | 311 |
| ΔEnd | 32 |
| ΔJunc | 34 |
| ΔEuler | 311 |

---

### Sample 140: manhattan_eval_00076 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00076.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00076_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.426 |
| Dice | 0.598 |
| BF1@2px | 0.451 |
| SkF1@1px | 0.238 |
| ASSD | 3.857 |
| HD95 | 12.042 |
| X-Corr | 0.620 |
| Y-Corr | 0.509 |
| ΔComp | 427 |
| ΔEnd | 33 |
| ΔJunc | 10 |
| ΔEuler | 426 |

---

### Sample 141: manhattan_eval_00077 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00077.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00077_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.411 |
| Dice | 0.583 |
| BF1@2px | 0.430 |
| SkF1@1px | 0.187 |
| ASSD | 4.155 |
| HD95 | 15.000 |
| X-Corr | 0.258 |
| Y-Corr | 0.226 |
| ΔComp | 280 |
| ΔEnd | 25 |
| ΔJunc | 49 |
| ΔEuler | 280 |

---

### Sample 142: manhattan_eval_00078 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00078.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00078_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.493 |
| Dice | 0.661 |
| BF1@2px | 0.615 |
| SkF1@1px | 0.509 |
| ASSD | 2.617 |
| HD95 | 9.000 |
| X-Corr | 0.311 |
| Y-Corr | 0.512 |
| ΔComp | 294 |
| ΔEnd | 26 |
| ΔJunc | 59 |
| ΔEuler | 295 |

---

### Sample 143: manhattan_eval_00079 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00079.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00079_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.563 |
| Dice | 0.720 |
| BF1@2px | 0.352 |
| SkF1@1px | 0.140 |
| ASSD | 4.398 |
| HD95 | 11.000 |
| X-Corr | 0.592 |
| Y-Corr | 0.488 |
| ΔComp | 234 |
| ΔEnd | 23 |
| ΔJunc | 32 |
| ΔEuler | 234 |

---

### Sample 144: manhattan_eval_00080 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00080.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00080_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.322 |
| Dice | 0.487 |
| BF1@2px | 0.464 |
| SkF1@1px | 0.227 |
| ASSD | 3.522 |
| HD95 | 9.088 |
| X-Corr | 0.337 |
| Y-Corr | 0.214 |
| ΔComp | 358 |
| ΔEnd | 30 |
| ΔJunc | 9 |
| ΔEuler | 359 |

---

### Sample 145: manhattan_eval_00081 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00081.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00081_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.411 |
| Dice | 0.583 |
| BF1@2px | 0.478 |
| SkF1@1px | 0.178 |
| ASSD | 3.328 |
| HD95 | 9.000 |
| X-Corr | 0.224 |
| Y-Corr | 0.200 |
| ΔComp | 316 |
| ΔEnd | 18 |
| ΔJunc | 1 |
| ΔEuler | 316 |

---

### Sample 146: manhattan_eval_00082 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00082.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00082_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.519 |
| Dice | 0.684 |
| BF1@2px | 0.655 |
| SkF1@1px | 0.590 |
| ASSD | 3.262 |
| HD95 | 17.000 |
| X-Corr | 0.668 |
| Y-Corr | 0.548 |
| ΔComp | 346 |
| ΔEnd | 26 |
| ΔJunc | 14 |
| ΔEuler | 345 |

---

### Sample 147: manhattan_eval_00083 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00083.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00083_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.626 |
| Dice | 0.770 |
| BF1@2px | 0.664 |
| SkF1@1px | 0.534 |
| ASSD | 2.386 |
| HD95 | 9.000 |
| X-Corr | 0.438 |
| Y-Corr | 0.694 |
| ΔComp | 263 |
| ΔEnd | 30 |
| ΔJunc | 7 |
| ΔEuler | 264 |

---

### Sample 148: manhattan_eval_00084 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00084.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00084_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.564 |
| Dice | 0.721 |
| BF1@2px | 0.671 |
| SkF1@1px | 0.556 |
| ASSD | 2.769 |
| HD95 | 12.166 |
| X-Corr | 0.295 |
| Y-Corr | 0.701 |
| ΔComp | 241 |
| ΔEnd | 21 |
| ΔJunc | 45 |
| ΔEuler | 241 |

---

### Sample 149: manhattan_eval_00085 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00085.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00085_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.472 |
| Dice | 0.641 |
| BF1@2px | 0.406 |
| SkF1@1px | 0.151 |
| ASSD | 3.454 |
| HD95 | 9.220 |
| X-Corr | 0.605 |
| Y-Corr | 0.258 |
| ΔComp | 263 |
| ΔEnd | 17 |
| ΔJunc | 25 |
| ΔEuler | 264 |

---

### Sample 150: manhattan_eval_00086 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00086.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00086_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.599 |
| Dice | 0.749 |
| BF1@2px | 0.641 |
| SkF1@1px | 0.533 |
| ASSD | 3.034 |
| HD95 | 12.000 |
| X-Corr | 0.793 |
| Y-Corr | 0.744 |
| ΔComp | 275 |
| ΔEnd | 26 |
| ΔJunc | 35 |
| ΔEuler | 274 |

---

### Sample 151: manhattan_eval_00087 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00087.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00087_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.514 |
| Dice | 0.679 |
| BF1@2px | 0.502 |
| SkF1@1px | 0.224 |
| ASSD | 3.295 |
| HD95 | 11.000 |
| X-Corr | 0.308 |
| Y-Corr | 0.588 |
| ΔComp | 331 |
| ΔEnd | 25 |
| ΔJunc | 36 |
| ΔEuler | 331 |

---

### Sample 152: manhattan_eval_00088 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00088.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00088_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.510 |
| Dice | 0.675 |
| BF1@2px | 0.595 |
| SkF1@1px | 0.372 |
| ASSD | 2.851 |
| HD95 | 9.899 |
| X-Corr | 0.538 |
| Y-Corr | 0.463 |
| ΔComp | 317 |
| ΔEnd | 21 |
| ΔJunc | 34 |
| ΔEuler | 316 |

---

### Sample 153: manhattan_eval_00089 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00089.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00089_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.445 |
| Dice | 0.616 |
| BF1@2px | 0.603 |
| SkF1@1px | 0.241 |
| ASSD | 2.511 |
| HD95 | 7.000 |
| X-Corr | 0.428 |
| Y-Corr | 0.279 |
| ΔComp | 335 |
| ΔEnd | 27 |
| ΔJunc | 31 |
| ΔEuler | 334 |

---

### Sample 154: manhattan_eval_00090 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00090.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00090_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.414 |
| Dice | 0.585 |
| BF1@2px | 0.371 |
| SkF1@1px | 0.192 |
| ASSD | 4.059 |
| HD95 | 14.000 |
| X-Corr | 0.040 |
| Y-Corr | 0.313 |
| ΔComp | 316 |
| ΔEnd | 25 |
| ΔJunc | 5 |
| ΔEuler | 317 |

---

### Sample 155: manhattan_eval_00091 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00091.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00091_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.558 |
| Dice | 0.716 |
| BF1@2px | 0.360 |
| SkF1@1px | 0.198 |
| ASSD | 3.809 |
| HD95 | 12.000 |
| X-Corr | 0.680 |
| Y-Corr | 0.348 |
| ΔComp | 247 |
| ΔEnd | 29 |
| ΔJunc | 13 |
| ΔEuler | 247 |

---

### Sample 156: manhattan_eval_00092 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00092.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00092_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.433 |
| Dice | 0.605 |
| BF1@2px | 0.357 |
| SkF1@1px | 0.087 |
| ASSD | 4.447 |
| HD95 | 13.000 |
| X-Corr | 0.723 |
| Y-Corr | 0.469 |
| ΔComp | 328 |
| ΔEnd | 33 |
| ΔJunc | 16 |
| ΔEuler | 329 |

---

### Sample 157: manhattan_eval_00093 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00093.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00093_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.579 |
| Dice | 0.733 |
| BF1@2px | 0.625 |
| SkF1@1px | 0.357 |
| ASSD | 3.394 |
| HD95 | 12.000 |
| X-Corr | 0.097 |
| Y-Corr | 0.582 |
| ΔComp | 201 |
| ΔEnd | 17 |
| ΔJunc | 34 |
| ΔEuler | 200 |

---

### Sample 158: manhattan_eval_00094 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00094.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00094_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.478 |
| Dice | 0.647 |
| BF1@2px | 0.412 |
| SkF1@1px | 0.217 |
| ASSD | 3.470 |
| HD95 | 9.000 |
| X-Corr | 0.714 |
| Y-Corr | 0.304 |
| ΔComp | 270 |
| ΔEnd | 15 |
| ΔJunc | 10 |
| ΔEuler | 270 |

---

### Sample 159: manhattan_eval_00095 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00095.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00095_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.522 |
| Dice | 0.686 |
| BF1@2px | 0.497 |
| SkF1@1px | 0.197 |
| ASSD | 3.310 |
| HD95 | 9.476 |
| X-Corr | 0.532 |
| Y-Corr | 0.559 |
| ΔComp | 290 |
| ΔEnd | 39 |
| ΔJunc | 4 |
| ΔEuler | 291 |

---

### Sample 160: manhattan_eval_00096 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00096.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00096_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.418 |
| Dice | 0.590 |
| BF1@2px | 0.420 |
| SkF1@1px | 0.142 |
| ASSD | 3.928 |
| HD95 | 11.662 |
| X-Corr | 0.464 |
| Y-Corr | 0.494 |
| ΔComp | 362 |
| ΔEnd | 49 |
| ΔJunc | 9 |
| ΔEuler | 361 |

---

### Sample 161: manhattan_eval_00097 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00097.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00097_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.558 |
| Dice | 0.717 |
| BF1@2px | 0.608 |
| SkF1@1px | 0.369 |
| ASSD | 3.598 |
| HD95 | 13.000 |
| X-Corr | 0.327 |
| Y-Corr | 0.598 |
| ΔComp | 244 |
| ΔEnd | 18 |
| ΔJunc | 119 |
| ΔEuler | 244 |

---

### Sample 162: manhattan_eval_00098 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00098.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00098_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.546 |
| Dice | 0.706 |
| BF1@2px | 0.625 |
| SkF1@1px | 0.272 |
| ASSD | 2.667 |
| HD95 | 8.000 |
| X-Corr | 0.031 |
| Y-Corr | 0.559 |
| ΔComp | 271 |
| ΔEnd | 23 |
| ΔJunc | 28 |
| ΔEuler | 271 |

---

### Sample 163: manhattan_eval_00099 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00099.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00099_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.426 |
| Dice | 0.598 |
| BF1@2px | 0.536 |
| SkF1@1px | 0.228 |
| ASSD | 2.947 |
| HD95 | 9.000 |
| X-Corr | 0.149 |
| Y-Corr | 0.305 |
| ΔComp | 275 |
| ΔEnd | 18 |
| ΔJunc | 19 |
| ΔEuler | 276 |

---

### Sample 164: manhattan_eval_00100 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00100.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00100_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.465 |
| Dice | 0.635 |
| BF1@2px | 0.603 |
| SkF1@1px | 0.542 |
| ASSD | 3.413 |
| HD95 | 14.000 |
| X-Corr | 0.635 |
| Y-Corr | 0.707 |
| ΔComp | 372 |
| ΔEnd | 43 |
| ΔJunc | 7 |
| ΔEuler | 372 |

---

### Sample 165: manhattan_eval_00101 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00101.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00101_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.633 |
| Dice | 0.776 |
| BF1@2px | 0.702 |
| SkF1@1px | 0.651 |
| ASSD | 2.108 |
| HD95 | 8.062 |
| X-Corr | 0.839 |
| Y-Corr | 0.803 |
| ΔComp | 343 |
| ΔEnd | 43 |
| ΔJunc | 2 |
| ΔEuler | 342 |

---

### Sample 166: manhattan_eval_00102 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00102.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00102_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.640 |
| Dice | 0.780 |
| BF1@2px | 0.697 |
| SkF1@1px | 0.659 |
| ASSD | 2.703 |
| HD95 | 12.702 |
| X-Corr | 0.410 |
| Y-Corr | 0.871 |
| ΔComp | 366 |
| ΔEnd | 30 |
| ΔJunc | 26 |
| ΔEuler | 365 |

---

### Sample 167: manhattan_eval_00103 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00103.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00103_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.418 |
| Dice | 0.589 |
| BF1@2px | 0.521 |
| SkF1@1px | 0.255 |
| ASSD | 3.168 |
| HD95 | 9.000 |
| X-Corr | 0.418 |
| Y-Corr | 0.357 |
| ΔComp | 306 |
| ΔEnd | 30 |
| ΔJunc | 42 |
| ΔEuler | 306 |

---

### Sample 168: manhattan_eval_00104 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00104.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00104_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.449 |
| Dice | 0.620 |
| BF1@2px | 0.492 |
| SkF1@1px | 0.392 |
| ASSD | 3.766 |
| HD95 | 13.000 |
| X-Corr | 0.222 |
| Y-Corr | 0.611 |
| ΔComp | 394 |
| ΔEnd | 17 |
| ΔJunc | 26 |
| ΔEuler | 395 |

---

### Sample 169: manhattan_eval_00105 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00105.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00105_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.517 |
| Dice | 0.682 |
| BF1@2px | 0.463 |
| SkF1@1px | 0.209 |
| ASSD | 4.010 |
| HD95 | 12.530 |
| X-Corr | 0.880 |
| Y-Corr | 0.610 |
| ΔComp | 285 |
| ΔEnd | 27 |
| ΔJunc | 35 |
| ΔEuler | 284 |

---

### Sample 170: manhattan_eval_00106 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00106.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00106_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.362 |
| Dice | 0.531 |
| BF1@2px | 0.506 |
| SkF1@1px | 0.173 |
| ASSD | 3.515 |
| HD95 | 11.000 |
| X-Corr | 0.731 |
| Y-Corr | -0.045 |
| ΔComp | 277 |
| ΔEnd | 20 |
| ΔJunc | 42 |
| ΔEuler | 277 |

---

### Sample 171: manhattan_eval_00107 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00107.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00107_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.456 |
| Dice | 0.626 |
| BF1@2px | 0.454 |
| SkF1@1px | 0.266 |
| ASSD | 3.590 |
| HD95 | 10.000 |
| X-Corr | 0.357 |
| Y-Corr | 0.368 |
| ΔComp | 287 |
| ΔEnd | 20 |
| ΔJunc | 1 |
| ΔEuler | 286 |

---

### Sample 172: manhattan_eval_00108 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00108.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00108_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.480 |
| Dice | 0.648 |
| BF1@2px | 0.526 |
| SkF1@1px | 0.298 |
| ASSD | 3.477 |
| HD95 | 12.000 |
| X-Corr | 0.656 |
| Y-Corr | 0.437 |
| ΔComp | 302 |
| ΔEnd | 24 |
| ΔJunc | 81 |
| ΔEuler | 301 |

---

### Sample 173: manhattan_eval_00109 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00109.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00109_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.518 |
| Dice | 0.682 |
| BF1@2px | 0.476 |
| SkF1@1px | 0.165 |
| ASSD | 3.331 |
| HD95 | 12.000 |
| X-Corr | 0.564 |
| Y-Corr | 0.509 |
| ΔComp | 241 |
| ΔEnd | 20 |
| ΔJunc | 19 |
| ΔEuler | 239 |

---

### Sample 174: manhattan_eval_00110 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00110.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00110_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.450 |
| Dice | 0.621 |
| BF1@2px | 0.650 |
| SkF1@1px | 0.585 |
| ASSD | 2.667 |
| HD95 | 10.000 |
| X-Corr | 0.185 |
| Y-Corr | 0.730 |
| ΔComp | 327 |
| ΔEnd | 23 |
| ΔJunc | 22 |
| ΔEuler | 326 |

---

### Sample 175: manhattan_eval_00111 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00111.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00111_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.470 |
| Dice | 0.639 |
| BF1@2px | 0.491 |
| SkF1@1px | 0.218 |
| ASSD | 3.271 |
| HD95 | 10.000 |
| X-Corr | 0.571 |
| Y-Corr | 0.509 |
| ΔComp | 300 |
| ΔEnd | 17 |
| ΔJunc | 7 |
| ΔEuler | 301 |

---

### Sample 176: manhattan_eval_00112 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00112.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00112_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.319 |
| Dice | 0.484 |
| BF1@2px | 0.450 |
| SkF1@1px | 0.224 |
| ASSD | 4.326 |
| HD95 | 14.000 |
| X-Corr | 0.844 |
| Y-Corr | 0.053 |
| ΔComp | 374 |
| ΔEnd | 25 |
| ΔJunc | 6 |
| ΔEuler | 374 |

---

### Sample 177: manhattan_eval_00113 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00113.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00113_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.602 |
| Dice | 0.751 |
| BF1@2px | 0.548 |
| SkF1@1px | 0.287 |
| ASSD | 3.676 |
| HD95 | 13.000 |
| X-Corr | 0.623 |
| Y-Corr | 0.526 |
| ΔComp | 241 |
| ΔEnd | 20 |
| ΔJunc | 62 |
| ΔEuler | 241 |

---

### Sample 178: manhattan_eval_00114 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00114.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00114_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.579 |
| Dice | 0.734 |
| BF1@2px | 0.714 |
| SkF1@1px | 0.643 |
| ASSD | 2.051 |
| HD95 | 9.000 |
| X-Corr | 0.379 |
| Y-Corr | 0.772 |
| ΔComp | 353 |
| ΔEnd | 34 |
| ΔJunc | 42 |
| ΔEuler | 352 |

---

### Sample 179: manhattan_eval_00115 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00115.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00115_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.471 |
| Dice | 0.640 |
| BF1@2px | 0.398 |
| SkF1@1px | 0.185 |
| ASSD | 3.774 |
| HD95 | 10.700 |
| X-Corr | 0.571 |
| Y-Corr | 0.445 |
| ΔComp | 357 |
| ΔEnd | 34 |
| ΔJunc | 10 |
| ΔEuler | 356 |

---

### Sample 180: manhattan_eval_00116 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00116.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00116_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.508 |
| Dice | 0.674 |
| BF1@2px | 0.466 |
| SkF1@1px | 0.172 |
| ASSD | 3.583 |
| HD95 | 10.000 |
| X-Corr | 0.837 |
| Y-Corr | 0.492 |
| ΔComp | 249 |
| ΔEnd | 24 |
| ΔJunc | 58 |
| ΔEuler | 250 |

---

### Sample 181: manhattan_eval_00117 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00117.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00117_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.314 |
| Dice | 0.478 |
| BF1@2px | 0.484 |
| SkF1@1px | 0.290 |
| ASSD | 4.245 |
| HD95 | 17.000 |
| X-Corr | 0.119 |
| Y-Corr | 0.241 |
| ΔComp | 361 |
| ΔEnd | 27 |
| ΔJunc | 2 |
| ΔEuler | 362 |

---

### Sample 182: manhattan_eval_00118 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00118.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00118_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.489 |
| Dice | 0.657 |
| BF1@2px | 0.513 |
| SkF1@1px | 0.235 |
| ASSD | 3.000 |
| HD95 | 7.810 |
| X-Corr | 0.779 |
| Y-Corr | 0.428 |
| ΔComp | 307 |
| ΔEnd | 16 |
| ΔJunc | 13 |
| ΔEuler | 307 |

---

### Sample 183: manhattan_eval_00119 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00119.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00119_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.394 |
| Dice | 0.565 |
| BF1@2px | 0.403 |
| SkF1@1px | 0.163 |
| ASSD | 4.490 |
| HD95 | 19.000 |
| X-Corr | 0.659 |
| Y-Corr | 0.462 |
| ΔComp | 321 |
| ΔEnd | 21 |
| ΔJunc | 18 |
| ΔEuler | 322 |

---

### Sample 184: manhattan_eval_00120 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00120.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00120_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.411 |
| Dice | 0.582 |
| BF1@2px | 0.445 |
| SkF1@1px | 0.264 |
| ASSD | 3.796 |
| HD95 | 14.000 |
| X-Corr | 0.664 |
| Y-Corr | 0.483 |
| ΔComp | 374 |
| ΔEnd | 32 |
| ΔJunc | 0 |
| ΔEuler | 376 |

---

### Sample 185: manhattan_eval_00121 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00121.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00121_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.384 |
| Dice | 0.555 |
| BF1@2px | 0.363 |
| SkF1@1px | 0.189 |
| ASSD | 4.228 |
| HD95 | 14.542 |
| X-Corr | 0.806 |
| Y-Corr | 0.135 |
| ΔComp | 373 |
| ΔEnd | 31 |
| ΔJunc | 12 |
| ΔEuler | 373 |

---

### Sample 186: manhattan_eval_00122 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00122.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00122_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.302 |
| Dice | 0.464 |
| BF1@2px | 0.410 |
| SkF1@1px | 0.147 |
| ASSD | 3.927 |
| HD95 | 12.000 |
| X-Corr | 0.648 |
| Y-Corr | 0.097 |
| ΔComp | 407 |
| ΔEnd | 26 |
| ΔJunc | 35 |
| ΔEuler | 406 |

---

### Sample 187: manhattan_eval_00123 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00123.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00123_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.323 |
| Dice | 0.488 |
| BF1@2px | 0.438 |
| SkF1@1px | 0.213 |
| ASSD | 4.887 |
| HD95 | 20.000 |
| X-Corr | 0.685 |
| Y-Corr | 0.283 |
| ΔComp | 376 |
| ΔEnd | 32 |
| ΔJunc | 28 |
| ΔEuler | 375 |

---

### Sample 188: manhattan_eval_00124 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00124.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00124_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.570 |
| Dice | 0.726 |
| BF1@2px | 0.648 |
| SkF1@1px | 0.563 |
| ASSD | 2.407 |
| HD95 | 9.000 |
| X-Corr | 0.123 |
| Y-Corr | 0.608 |
| ΔComp | 276 |
| ΔEnd | 26 |
| ΔJunc | 4 |
| ΔEuler | 276 |

---

### Sample 189: manhattan_eval_00125 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00125.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00125_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.430 |
| Dice | 0.601 |
| BF1@2px | 0.506 |
| SkF1@1px | 0.237 |
| ASSD | 3.333 |
| HD95 | 9.055 |
| X-Corr | 0.832 |
| Y-Corr | 0.310 |
| ΔComp | 291 |
| ΔEnd | 20 |
| ΔJunc | 7 |
| ΔEuler | 291 |

---

### Sample 190: manhattan_eval_00126 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00126.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00126_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.457 |
| Dice | 0.627 |
| BF1@2px | 0.565 |
| SkF1@1px | 0.359 |
| ASSD | 3.253 |
| HD95 | 12.000 |
| X-Corr | 0.463 |
| Y-Corr | 0.710 |
| ΔComp | 344 |
| ΔEnd | 18 |
| ΔJunc | 8 |
| ΔEuler | 344 |

---

### Sample 191: manhattan_eval_00127 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00127.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00127_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.630 |
| Dice | 0.773 |
| BF1@2px | 0.486 |
| SkF1@1px | 0.163 |
| ASSD | 3.992 |
| HD95 | 11.000 |
| X-Corr | 0.672 |
| Y-Corr | 0.509 |
| ΔComp | 240 |
| ΔEnd | 10 |
| ΔJunc | 33 |
| ΔEuler | 241 |

---

### Sample 192: manhattan_eval_00128 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00128.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00128_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.598 |
| Dice | 0.749 |
| BF1@2px | 0.726 |
| SkF1@1px | 0.681 |
| ASSD | 2.388 |
| HD95 | 9.000 |
| X-Corr | 0.804 |
| Y-Corr | 0.695 |
| ΔComp | 331 |
| ΔEnd | 32 |
| ΔJunc | 26 |
| ΔEuler | 331 |

---

### Sample 193: manhattan_eval_00129 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00129.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00129_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.507 |
| Dice | 0.673 |
| BF1@2px | 0.296 |
| SkF1@1px | 0.092 |
| ASSD | 4.351 |
| HD95 | 13.000 |
| X-Corr | 0.428 |
| Y-Corr | 0.367 |
| ΔComp | 240 |
| ΔEnd | 15 |
| ΔJunc | 11 |
| ΔEuler | 240 |

---

### Sample 194: manhattan_eval_00130 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00130.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00130_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.415 |
| Dice | 0.586 |
| BF1@2px | 0.457 |
| SkF1@1px | 0.229 |
| ASSD | 5.236 |
| HD95 | 20.644 |
| X-Corr | 0.555 |
| Y-Corr | 0.578 |
| ΔComp | 286 |
| ΔEnd | 26 |
| ΔJunc | 15 |
| ΔEuler | 286 |

---

### Sample 195: manhattan_eval_00131 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00131.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00131_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.507 |
| Dice | 0.673 |
| BF1@2px | 0.449 |
| SkF1@1px | 0.288 |
| ASSD | 3.576 |
| HD95 | 12.000 |
| X-Corr | 0.217 |
| Y-Corr | 0.470 |
| ΔComp | 224 |
| ΔEnd | 20 |
| ΔJunc | 47 |
| ΔEuler | 225 |

---

### Sample 196: manhattan_eval_00132 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00132.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00132_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.413 |
| Dice | 0.585 |
| BF1@2px | 0.541 |
| SkF1@1px | 0.166 |
| ASSD | 3.460 |
| HD95 | 10.000 |
| X-Corr | 0.411 |
| Y-Corr | 0.269 |
| ΔComp | 319 |
| ΔEnd | 15 |
| ΔJunc | 18 |
| ΔEuler | 319 |

---

### Sample 197: manhattan_eval_00133 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00133.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00133_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.394 |
| Dice | 0.565 |
| BF1@2px | 0.334 |
| SkF1@1px | 0.107 |
| ASSD | 3.660 |
| HD95 | 8.000 |
| X-Corr | 0.497 |
| Y-Corr | 0.320 |
| ΔComp | 338 |
| ΔEnd | 28 |
| ΔJunc | 27 |
| ΔEuler | 337 |

---

### Sample 198: manhattan_eval_00134 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00134.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00134_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.590 |
| Dice | 0.742 |
| BF1@2px | 0.710 |
| SkF1@1px | 0.656 |
| ASSD | 2.268 |
| HD95 | 9.000 |
| X-Corr | 0.721 |
| Y-Corr | 0.789 |
| ΔComp | 275 |
| ΔEnd | 15 |
| ΔJunc | 46 |
| ΔEuler | 274 |

---

### Sample 199: manhattan_eval_00135 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00135.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00135_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.457 |
| Dice | 0.627 |
| BF1@2px | 0.433 |
| SkF1@1px | 0.211 |
| ASSD | 3.424 |
| HD95 | 10.000 |
| X-Corr | 0.696 |
| Y-Corr | 0.284 |
| ΔComp | 305 |
| ΔEnd | 7 |
| ΔJunc | 34 |
| ΔEuler | 306 |

---

### Sample 200: manhattan_eval_00136 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00136.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00136_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.424 |
| Dice | 0.595 |
| BF1@2px | 0.364 |
| SkF1@1px | 0.188 |
| ASSD | 3.609 |
| HD95 | 9.220 |
| X-Corr | 0.425 |
| Y-Corr | 0.384 |
| ΔComp | 392 |
| ΔEnd | 10 |
| ΔJunc | 7 |
| ΔEuler | 393 |

---

### Sample 201: manhattan_eval_00137 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00137.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00137_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.376 |
| Dice | 0.546 |
| BF1@2px | 0.440 |
| SkF1@1px | 0.174 |
| ASSD | 4.039 |
| HD95 | 12.000 |
| X-Corr | 0.329 |
| Y-Corr | 0.354 |
| ΔComp | 324 |
| ΔEnd | 43 |
| ΔJunc | 10 |
| ΔEuler | 324 |

---

### Sample 202: manhattan_eval_00138 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00138.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00138_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.368 |
| Dice | 0.538 |
| BF1@2px | 0.374 |
| SkF1@1px | 0.157 |
| ASSD | 4.216 |
| HD95 | 13.000 |
| X-Corr | 0.647 |
| Y-Corr | 0.472 |
| ΔComp | 359 |
| ΔEnd | 8 |
| ΔJunc | 0 |
| ΔEuler | 358 |

---

### Sample 203: manhattan_eval_00139 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00139.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00139_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.336 |
| Dice | 0.504 |
| BF1@2px | 0.390 |
| SkF1@1px | 0.200 |
| ASSD | 4.592 |
| HD95 | 20.000 |
| X-Corr | 0.313 |
| Y-Corr | 0.056 |
| ΔComp | 382 |
| ΔEnd | 17 |
| ΔJunc | 4 |
| ΔEuler | 381 |

---

### Sample 204: manhattan_eval_00140 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00140.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00140_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.418 |
| Dice | 0.590 |
| BF1@2px | 0.493 |
| SkF1@1px | 0.170 |
| ASSD | 3.400 |
| HD95 | 10.000 |
| X-Corr | 0.647 |
| Y-Corr | 0.272 |
| ΔComp | 319 |
| ΔEnd | 34 |
| ΔJunc | 16 |
| ΔEuler | 318 |

---

### Sample 205: manhattan_eval_00141 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00141.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00141_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.408 |
| Dice | 0.580 |
| BF1@2px | 0.563 |
| SkF1@1px | 0.120 |
| ASSD | 2.959 |
| HD95 | 10.000 |
| X-Corr | 0.192 |
| Y-Corr | 0.296 |
| ΔComp | 348 |
| ΔEnd | 22 |
| ΔJunc | 11 |
| ΔEuler | 348 |

---

### Sample 206: manhattan_eval_00142 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00142.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00142_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.523 |
| Dice | 0.687 |
| BF1@2px | 0.627 |
| SkF1@1px | 0.622 |
| ASSD | 2.917 |
| HD95 | 12.000 |
| X-Corr | 0.381 |
| Y-Corr | 0.799 |
| ΔComp | 377 |
| ΔEnd | 37 |
| ΔJunc | 18 |
| ΔEuler | 376 |

---

### Sample 207: manhattan_eval_00143 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00143.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00143_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.317 |
| Dice | 0.481 |
| BF1@2px | 0.425 |
| SkF1@1px | 0.097 |
| ASSD | 4.917 |
| HD95 | 17.000 |
| X-Corr | 0.180 |
| Y-Corr | 0.161 |
| ΔComp | 308 |
| ΔEnd | 24 |
| ΔJunc | 10 |
| ΔEuler | 309 |

---

### Sample 208: manhattan_eval_00144 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00144.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00144_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.612 |
| Dice | 0.760 |
| BF1@2px | 0.644 |
| SkF1@1px | 0.440 |
| ASSD | 2.890 |
| HD95 | 11.623 |
| X-Corr | 0.652 |
| Y-Corr | 0.743 |
| ΔComp | 243 |
| ΔEnd | 28 |
| ΔJunc | 4 |
| ΔEuler | 244 |

---

### Sample 209: manhattan_eval_00145 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00145.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00145_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.352 |
| Dice | 0.520 |
| BF1@2px | 0.372 |
| SkF1@1px | 0.093 |
| ASSD | 4.111 |
| HD95 | 12.000 |
| X-Corr | 0.756 |
| Y-Corr | 0.208 |
| ΔComp | 336 |
| ΔEnd | 32 |
| ΔJunc | 24 |
| ΔEuler | 336 |

---

### Sample 210: manhattan_eval_00146 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00146.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00146_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.345 |
| Dice | 0.514 |
| BF1@2px | 0.396 |
| SkF1@1px | 0.115 |
| ASSD | 4.508 |
| HD95 | 14.062 |
| X-Corr | 0.489 |
| Y-Corr | 0.365 |
| ΔComp | 363 |
| ΔEnd | 12 |
| ΔJunc | 10 |
| ΔEuler | 363 |

---

### Sample 211: manhattan_eval_00147 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00147.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00147_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.404 |
| Dice | 0.576 |
| BF1@2px | 0.433 |
| SkF1@1px | 0.197 |
| ASSD | 3.530 |
| HD95 | 9.849 |
| X-Corr | 0.627 |
| Y-Corr | 0.363 |
| ΔComp | 276 |
| ΔEnd | 14 |
| ΔJunc | 20 |
| ΔEuler | 276 |

---

### Sample 212: manhattan_eval_00148 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00148.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00148_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.413 |
| Dice | 0.585 |
| BF1@2px | 0.404 |
| SkF1@1px | 0.192 |
| ASSD | 4.132 |
| HD95 | 13.000 |
| X-Corr | 0.505 |
| Y-Corr | 0.384 |
| ΔComp | 328 |
| ΔEnd | 33 |
| ΔJunc | 34 |
| ΔEuler | 328 |

---

### Sample 213: manhattan_eval_00149 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00149.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00149_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.645 |
| Dice | 0.784 |
| BF1@2px | 0.645 |
| SkF1@1px | 0.419 |
| ASSD | 2.910 |
| HD95 | 11.000 |
| X-Corr | 0.634 |
| Y-Corr | 0.683 |
| ΔComp | 209 |
| ΔEnd | 19 |
| ΔJunc | 86 |
| ΔEuler | 208 |

---

### Sample 214: manhattan_eval_00150 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00150.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00150_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.389 |
| Dice | 0.560 |
| BF1@2px | 0.395 |
| SkF1@1px | 0.197 |
| ASSD | 3.766 |
| HD95 | 10.000 |
| X-Corr | 0.707 |
| Y-Corr | 0.314 |
| ΔComp | 412 |
| ΔEnd | 29 |
| ΔJunc | 5 |
| ΔEuler | 412 |

---

### Sample 215: manhattan_eval_00151 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00151.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00151_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.391 |
| Dice | 0.562 |
| BF1@2px | 0.462 |
| SkF1@1px | 0.244 |
| ASSD | 3.726 |
| HD95 | 12.108 |
| X-Corr | 0.636 |
| Y-Corr | 0.461 |
| ΔComp | 354 |
| ΔEnd | 33 |
| ΔJunc | 18 |
| ΔEuler | 353 |

---

### Sample 216: manhattan_eval_00152 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00152.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00152_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.379 |
| Dice | 0.550 |
| BF1@2px | 0.424 |
| SkF1@1px | 0.182 |
| ASSD | 3.652 |
| HD95 | 11.000 |
| X-Corr | 0.118 |
| Y-Corr | 0.284 |
| ΔComp | 330 |
| ΔEnd | 14 |
| ΔJunc | 18 |
| ΔEuler | 330 |

---

### Sample 217: manhattan_eval_00153 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00153.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00153_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.452 |
| Dice | 0.623 |
| BF1@2px | 0.452 |
| SkF1@1px | 0.168 |
| ASSD | 3.541 |
| HD95 | 9.000 |
| X-Corr | 0.895 |
| Y-Corr | 0.387 |
| ΔComp | 312 |
| ΔEnd | 16 |
| ΔJunc | 6 |
| ΔEuler | 313 |

---

### Sample 218: manhattan_eval_00154 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00154.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00154_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.440 |
| Dice | 0.612 |
| BF1@2px | 0.452 |
| SkF1@1px | 0.261 |
| ASSD | 4.171 |
| HD95 | 14.036 |
| X-Corr | 0.447 |
| Y-Corr | 0.532 |
| ΔComp | 321 |
| ΔEnd | 37 |
| ΔJunc | 17 |
| ΔEuler | 320 |

---

### Sample 219: manhattan_eval_00155 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00155.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00155_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.426 |
| Dice | 0.597 |
| BF1@2px | 0.505 |
| SkF1@1px | 0.199 |
| ASSD | 3.128 |
| HD95 | 10.000 |
| X-Corr | 0.651 |
| Y-Corr | 0.379 |
| ΔComp | 315 |
| ΔEnd | 43 |
| ΔJunc | 29 |
| ΔEuler | 314 |

---

### Sample 220: manhattan_eval_00156 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00156.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00156_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.503 |
| Dice | 0.669 |
| BF1@2px | 0.569 |
| SkF1@1px | 0.366 |
| ASSD | 3.064 |
| HD95 | 10.000 |
| X-Corr | 0.418 |
| Y-Corr | 0.549 |
| ΔComp | 344 |
| ΔEnd | 19 |
| ΔJunc | 14 |
| ΔEuler | 345 |

---

### Sample 221: manhattan_eval_00157 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00157.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00157_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.552 |
| Dice | 0.711 |
| BF1@2px | 0.655 |
| SkF1@1px | 0.597 |
| ASSD | 3.074 |
| HD95 | 13.000 |
| X-Corr | 0.830 |
| Y-Corr | 0.755 |
| ΔComp | 377 |
| ΔEnd | 30 |
| ΔJunc | 24 |
| ΔEuler | 376 |

---

### Sample 222: manhattan_eval_00158 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00158.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00158_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.322 |
| Dice | 0.487 |
| BF1@2px | 0.409 |
| SkF1@1px | 0.114 |
| ASSD | 4.538 |
| HD95 | 17.567 |
| X-Corr | 0.525 |
| Y-Corr | 0.190 |
| ΔComp | 372 |
| ΔEnd | 16 |
| ΔJunc | 30 |
| ΔEuler | 372 |

---

### Sample 223: manhattan_eval_00159 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00159.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00159_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.647 |
| Dice | 0.786 |
| BF1@2px | 0.696 |
| SkF1@1px | 0.709 |
| ASSD | 2.313 |
| HD95 | 9.000 |
| X-Corr | 0.744 |
| Y-Corr | 0.882 |
| ΔComp | 377 |
| ΔEnd | 23 |
| ΔJunc | 18 |
| ΔEuler | 375 |

---

### Sample 224: manhattan_eval_00160 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00160.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00160_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.508 |
| Dice | 0.673 |
| BF1@2px | 0.560 |
| SkF1@1px | 0.315 |
| ASSD | 3.311 |
| HD95 | 11.779 |
| X-Corr | 0.534 |
| Y-Corr | 0.581 |
| ΔComp | 261 |
| ΔEnd | 19 |
| ΔJunc | 44 |
| ΔEuler | 261 |

---

### Sample 225: manhattan_eval_00161 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00161.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00161_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.318 |
| Dice | 0.482 |
| BF1@2px | 0.487 |
| SkF1@1px | 0.105 |
| ASSD | 3.788 |
| HD95 | 12.000 |
| X-Corr | 0.489 |
| Y-Corr | 0.167 |
| ΔComp | 321 |
| ΔEnd | 21 |
| ΔJunc | 55 |
| ΔEuler | 319 |

---

### Sample 226: manhattan_eval_00162 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00162.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00162_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.601 |
| Dice | 0.751 |
| BF1@2px | 0.684 |
| SkF1@1px | 0.569 |
| ASSD | 3.049 |
| HD95 | 17.000 |
| X-Corr | 0.642 |
| Y-Corr | 0.791 |
| ΔComp | 344 |
| ΔEnd | 31 |
| ΔJunc | 51 |
| ΔEuler | 343 |

---

### Sample 227: manhattan_eval_00163 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00163.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00163_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.533 |
| Dice | 0.695 |
| BF1@2px | 0.547 |
| SkF1@1px | 0.439 |
| ASSD | 3.231 |
| HD95 | 12.000 |
| X-Corr | 0.363 |
| Y-Corr | 0.753 |
| ΔComp | 274 |
| ΔEnd | 18 |
| ΔJunc | 65 |
| ΔEuler | 274 |

---

### Sample 228: manhattan_eval_00164 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00164.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00164_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.527 |
| Dice | 0.691 |
| BF1@2px | 0.503 |
| SkF1@1px | 0.160 |
| ASSD | 3.793 |
| HD95 | 12.000 |
| X-Corr | 0.686 |
| Y-Corr | 0.603 |
| ΔComp | 322 |
| ΔEnd | 19 |
| ΔJunc | 35 |
| ΔEuler | 322 |

---

### Sample 229: manhattan_eval_00165 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00165.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00165_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.386 |
| Dice | 0.557 |
| BF1@2px | 0.469 |
| SkF1@1px | 0.149 |
| ASSD | 3.809 |
| HD95 | 13.000 |
| X-Corr | 0.457 |
| Y-Corr | 0.245 |
| ΔComp | 299 |
| ΔEnd | 27 |
| ΔJunc | 42 |
| ΔEuler | 299 |

---

### Sample 230: manhattan_eval_00166 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00166.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00166_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.495 |
| Dice | 0.662 |
| BF1@2px | 0.614 |
| SkF1@1px | 0.483 |
| ASSD | 2.951 |
| HD95 | 10.000 |
| X-Corr | 0.538 |
| Y-Corr | 0.668 |
| ΔComp | 288 |
| ΔEnd | 22 |
| ΔJunc | 15 |
| ΔEuler | 288 |

---

### Sample 231: manhattan_eval_00167 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00167.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00167_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.393 |
| Dice | 0.564 |
| BF1@2px | 0.383 |
| SkF1@1px | 0.167 |
| ASSD | 3.726 |
| HD95 | 10.000 |
| X-Corr | 0.341 |
| Y-Corr | 0.218 |
| ΔComp | 344 |
| ΔEnd | 26 |
| ΔJunc | 47 |
| ΔEuler | 344 |

---

### Sample 232: manhattan_eval_00168 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00168.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00168_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.469 |
| Dice | 0.638 |
| BF1@2px | 0.467 |
| SkF1@1px | 0.135 |
| ASSD | 3.672 |
| HD95 | 11.167 |
| X-Corr | 0.774 |
| Y-Corr | 0.379 |
| ΔComp | 254 |
| ΔEnd | 32 |
| ΔJunc | 42 |
| ΔEuler | 255 |

---

### Sample 233: manhattan_eval_00169 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00169.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00169_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.440 |
| Dice | 0.611 |
| BF1@2px | 0.500 |
| SkF1@1px | 0.449 |
| ASSD | 4.174 |
| HD95 | 16.285 |
| X-Corr | -0.083 |
| Y-Corr | 0.710 |
| ΔComp | 405 |
| ΔEnd | 36 |
| ΔJunc | 10 |
| ΔEuler | 405 |

---

### Sample 234: manhattan_eval_00170 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00170.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00170_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.569 |
| Dice | 0.725 |
| BF1@2px | 0.529 |
| SkF1@1px | 0.093 |
| ASSD | 3.346 |
| HD95 | 9.849 |
| X-Corr | 0.283 |
| Y-Corr | 0.593 |
| ΔComp | 209 |
| ΔEnd | 18 |
| ΔJunc | 6 |
| ΔEuler | 209 |

---

### Sample 235: manhattan_eval_00171 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00171.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00171_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.453 |
| Dice | 0.623 |
| BF1@2px | 0.510 |
| SkF1@1px | 0.200 |
| ASSD | 2.795 |
| HD95 | 8.000 |
| X-Corr | 0.616 |
| Y-Corr | 0.376 |
| ΔComp | 323 |
| ΔEnd | 21 |
| ΔJunc | 10 |
| ΔEuler | 323 |

---

### Sample 236: manhattan_eval_00172 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00172.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00172_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.502 |
| Dice | 0.669 |
| BF1@2px | 0.598 |
| SkF1@1px | 0.372 |
| ASSD | 3.161 |
| HD95 | 11.000 |
| X-Corr | 0.369 |
| Y-Corr | 0.685 |
| ΔComp | 269 |
| ΔEnd | 25 |
| ΔJunc | 54 |
| ΔEuler | 268 |

---

### Sample 237: manhattan_eval_00173 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00173.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00173_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.470 |
| Dice | 0.639 |
| BF1@2px | 0.401 |
| SkF1@1px | 0.219 |
| ASSD | 3.826 |
| HD95 | 12.000 |
| X-Corr | 0.295 |
| Y-Corr | 0.499 |
| ΔComp | 292 |
| ΔEnd | 31 |
| ΔJunc | 39 |
| ΔEuler | 292 |

---

### Sample 238: manhattan_eval_00174 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00174.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00174_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.406 |
| Dice | 0.577 |
| BF1@2px | 0.492 |
| SkF1@1px | 0.062 |
| ASSD | 3.075 |
| HD95 | 7.000 |
| X-Corr | 0.263 |
| Y-Corr | 0.189 |
| ΔComp | 321 |
| ΔEnd | 11 |
| ΔJunc | 49 |
| ΔEuler | 319 |

---

### Sample 239: manhattan_eval_00175 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00175.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00175_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.584 |
| Dice | 0.737 |
| BF1@2px | 0.758 |
| SkF1@1px | 0.650 |
| ASSD | 2.129 |
| HD95 | 9.000 |
| X-Corr | 0.143 |
| Y-Corr | 0.807 |
| ΔComp | 334 |
| ΔEnd | 13 |
| ΔJunc | 21 |
| ΔEuler | 334 |

---

### Sample 240: manhattan_eval_00176 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00176.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00176_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.415 |
| Dice | 0.587 |
| BF1@2px | 0.547 |
| SkF1@1px | 0.330 |
| ASSD | 3.492 |
| HD95 | 13.228 |
| X-Corr | 0.514 |
| Y-Corr | 0.398 |
| ΔComp | 363 |
| ΔEnd | 16 |
| ΔJunc | 16 |
| ΔEuler | 363 |

---

### Sample 241: manhattan_eval_00177 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00177.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00177_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.493 |
| Dice | 0.661 |
| BF1@2px | 0.569 |
| SkF1@1px | 0.291 |
| ASSD | 2.925 |
| HD95 | 8.246 |
| X-Corr | 0.672 |
| Y-Corr | 0.436 |
| ΔComp | 268 |
| ΔEnd | 18 |
| ΔJunc | 23 |
| ΔEuler | 268 |

---

### Sample 242: manhattan_eval_00178 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00178.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00178_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.418 |
| Dice | 0.590 |
| BF1@2px | 0.568 |
| SkF1@1px | 0.333 |
| ASSD | 2.847 |
| HD95 | 8.000 |
| X-Corr | 0.509 |
| Y-Corr | 0.359 |
| ΔComp | 340 |
| ΔEnd | 28 |
| ΔJunc | 29 |
| ΔEuler | 339 |

---

### Sample 243: manhattan_eval_00179 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00179.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00179_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.454 |
| Dice | 0.625 |
| BF1@2px | 0.603 |
| SkF1@1px | 0.301 |
| ASSD | 2.796 |
| HD95 | 10.000 |
| X-Corr | 0.302 |
| Y-Corr | 0.319 |
| ΔComp | 258 |
| ΔEnd | 26 |
| ΔJunc | 33 |
| ΔEuler | 257 |

---

### Sample 244: manhattan_eval_00180 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00180.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00180_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.414 |
| Dice | 0.586 |
| BF1@2px | 0.429 |
| SkF1@1px | 0.098 |
| ASSD | 3.723 |
| HD95 | 11.000 |
| X-Corr | 0.379 |
| Y-Corr | 0.336 |
| ΔComp | 290 |
| ΔEnd | 31 |
| ΔJunc | 15 |
| ΔEuler | 290 |

---

### Sample 245: manhattan_eval_00181 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00181.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00181_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.487 |
| Dice | 0.655 |
| BF1@2px | 0.565 |
| SkF1@1px | 0.368 |
| ASSD | 3.088 |
| HD95 | 9.000 |
| X-Corr | 0.650 |
| Y-Corr | 0.410 |
| ΔComp | 278 |
| ΔEnd | 9 |
| ΔJunc | 12 |
| ΔEuler | 279 |

---

### Sample 246: manhattan_eval_00182 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00182.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00182_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.567 |
| Dice | 0.723 |
| BF1@2px | 0.465 |
| SkF1@1px | 0.215 |
| ASSD | 3.374 |
| HD95 | 9.899 |
| X-Corr | 0.617 |
| Y-Corr | 0.524 |
| ΔComp | 211 |
| ΔEnd | 14 |
| ΔJunc | 39 |
| ΔEuler | 210 |

---

### Sample 247: manhattan_eval_00183 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00183.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00183_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.517 |
| Dice | 0.682 |
| BF1@2px | 0.628 |
| SkF1@1px | 0.242 |
| ASSD | 2.716 |
| HD95 | 9.000 |
| X-Corr | 0.510 |
| Y-Corr | 0.383 |
| ΔComp | 227 |
| ΔEnd | 13 |
| ΔJunc | 56 |
| ΔEuler | 227 |

---

### Sample 248: manhattan_eval_00184 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00184.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00184_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.494 |
| Dice | 0.661 |
| BF1@2px | 0.393 |
| SkF1@1px | 0.121 |
| ASSD | 3.818 |
| HD95 | 11.838 |
| X-Corr | 0.171 |
| Y-Corr | 0.487 |
| ΔComp | 258 |
| ΔEnd | 16 |
| ΔJunc | 48 |
| ΔEuler | 256 |

---

### Sample 249: manhattan_eval_00185 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00185.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00185_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.429 |
| Dice | 0.601 |
| BF1@2px | 0.362 |
| SkF1@1px | 0.162 |
| ASSD | 3.712 |
| HD95 | 11.000 |
| X-Corr | -0.032 |
| Y-Corr | 0.388 |
| ΔComp | 388 |
| ΔEnd | 21 |
| ΔJunc | 29 |
| ΔEuler | 390 |

---

### Sample 250: manhattan_eval_00186 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00186.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00186_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.427 |
| Dice | 0.598 |
| BF1@2px | 0.430 |
| SkF1@1px | 0.194 |
| ASSD | 3.689 |
| HD95 | 12.000 |
| X-Corr | 0.707 |
| Y-Corr | 0.258 |
| ΔComp | 342 |
| ΔEnd | 25 |
| ΔJunc | 1 |
| ΔEuler | 342 |

---

### Sample 251: manhattan_eval_00187 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00187.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00187_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.423 |
| Dice | 0.594 |
| BF1@2px | 0.510 |
| SkF1@1px | 0.160 |
| ASSD | 3.373 |
| HD95 | 10.000 |
| X-Corr | 0.553 |
| Y-Corr | 0.364 |
| ΔComp | 310 |
| ΔEnd | 11 |
| ΔJunc | 14 |
| ΔEuler | 310 |

---

### Sample 252: manhattan_eval_00188 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00188.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00188_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.550 |
| Dice | 0.709 |
| BF1@2px | 0.588 |
| SkF1@1px | 0.482 |
| ASSD | 2.973 |
| HD95 | 11.000 |
| X-Corr | 0.521 |
| Y-Corr | 0.629 |
| ΔComp | 238 |
| ΔEnd | 27 |
| ΔJunc | 85 |
| ΔEuler | 238 |

---

### Sample 253: manhattan_eval_00189 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00189.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00189_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.525 |
| Dice | 0.689 |
| BF1@2px | 0.447 |
| SkF1@1px | 0.173 |
| ASSD | 3.754 |
| HD95 | 10.440 |
| X-Corr | 0.485 |
| Y-Corr | 0.553 |
| ΔComp | 252 |
| ΔEnd | 16 |
| ΔJunc | 49 |
| ΔEuler | 251 |

---

### Sample 254: manhattan_eval_00190 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00190.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00190_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.364 |
| Dice | 0.533 |
| BF1@2px | 0.394 |
| SkF1@1px | 0.175 |
| ASSD | 4.623 |
| HD95 | 15.000 |
| X-Corr | 0.768 |
| Y-Corr | 0.260 |
| ΔComp | 373 |
| ΔEnd | 14 |
| ΔJunc | 2 |
| ΔEuler | 372 |

---

### Sample 255: manhattan_eval_00191 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00191.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00191_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.515 |
| Dice | 0.680 |
| BF1@2px | 0.530 |
| SkF1@1px | 0.153 |
| ASSD | 2.793 |
| HD95 | 8.000 |
| X-Corr | 0.317 |
| Y-Corr | 0.448 |
| ΔComp | 286 |
| ΔEnd | 30 |
| ΔJunc | 20 |
| ΔEuler | 286 |

---

### Sample 256: manhattan_eval_00192 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00192.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00192_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.434 |
| Dice | 0.605 |
| BF1@2px | 0.391 |
| SkF1@1px | 0.252 |
| ASSD | 3.771 |
| HD95 | 14.000 |
| X-Corr | 0.580 |
| Y-Corr | 0.418 |
| ΔComp | 379 |
| ΔEnd | 36 |
| ΔJunc | 5 |
| ΔEuler | 379 |

---

### Sample 257: manhattan_eval_00193 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00193.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00193_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.588 |
| Dice | 0.741 |
| BF1@2px | 0.528 |
| SkF1@1px | 0.297 |
| ASSD | 3.938 |
| HD95 | 14.000 |
| X-Corr | -0.055 |
| Y-Corr | 0.749 |
| ΔComp | 215 |
| ΔEnd | 19 |
| ΔJunc | 78 |
| ΔEuler | 216 |

---

### Sample 258: manhattan_eval_00194 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00194.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00194_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.428 |
| Dice | 0.600 |
| BF1@2px | 0.473 |
| SkF1@1px | 0.228 |
| ASSD | 4.920 |
| HD95 | 20.616 |
| X-Corr | 0.773 |
| Y-Corr | 0.394 |
| ΔComp | 380 |
| ΔEnd | 33 |
| ΔJunc | 23 |
| ΔEuler | 379 |

---

### Sample 259: manhattan_eval_00195 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00195.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00195_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.351 |
| Dice | 0.519 |
| BF1@2px | 0.395 |
| SkF1@1px | 0.104 |
| ASSD | 5.246 |
| HD95 | 25.000 |
| X-Corr | 0.623 |
| Y-Corr | 0.121 |
| ΔComp | 385 |
| ΔEnd | 32 |
| ΔJunc | 12 |
| ΔEuler | 385 |

---

### Sample 260: manhattan_eval_00196 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00196.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00196_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.466 |
| Dice | 0.636 |
| BF1@2px | 0.319 |
| SkF1@1px | 0.161 |
| ASSD | 4.184 |
| HD95 | 11.705 |
| X-Corr | 0.195 |
| Y-Corr | 0.517 |
| ΔComp | 276 |
| ΔEnd | 20 |
| ΔJunc | 44 |
| ΔEuler | 277 |

---

### Sample 261: manhattan_eval_00197 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00197.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00197_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.518 |
| Dice | 0.682 |
| BF1@2px | 0.549 |
| SkF1@1px | 0.360 |
| ASSD | 3.579 |
| HD95 | 12.000 |
| X-Corr | 0.260 |
| Y-Corr | 0.712 |
| ΔComp | 299 |
| ΔEnd | 18 |
| ΔJunc | 34 |
| ΔEuler | 299 |

---

### Sample 262: manhattan_eval_00198 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00198.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00198_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.593 |
| Dice | 0.745 |
| BF1@2px | 0.671 |
| SkF1@1px | 0.509 |
| ASSD | 2.780 |
| HD95 | 11.000 |
| X-Corr | 0.384 |
| Y-Corr | 0.723 |
| ΔComp | 247 |
| ΔEnd | 21 |
| ΔJunc | 15 |
| ΔEuler | 247 |

---

### Sample 263: manhattan_eval_00199 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00199.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00199_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.390 |
| Dice | 0.561 |
| BF1@2px | 0.415 |
| SkF1@1px | 0.243 |
| ASSD | 3.244 |
| HD95 | 9.000 |
| X-Corr | 0.565 |
| Y-Corr | 0.311 |
| ΔComp | 398 |
| ΔEnd | 28 |
| ΔJunc | 10 |
| ΔEuler | 398 |

---

### Sample 264: manhattan_eval_00200 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00200.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00200_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.487 |
| Dice | 0.655 |
| BF1@2px | 0.568 |
| SkF1@1px | 0.569 |
| ASSD | 3.824 |
| HD95 | 19.077 |
| X-Corr | 0.546 |
| Y-Corr | 0.758 |
| ΔComp | 334 |
| ΔEnd | 29 |
| ΔJunc | 7 |
| ΔEuler | 334 |

---

### Sample 265: manhattan_eval_00201 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00201.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00201_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.632 |
| Dice | 0.774 |
| BF1@2px | 0.729 |
| SkF1@1px | 0.692 |
| ASSD | 2.852 |
| HD95 | 16.000 |
| X-Corr | 0.481 |
| Y-Corr | 0.895 |
| ΔComp | 384 |
| ΔEnd | 30 |
| ΔJunc | 4 |
| ΔEuler | 383 |

---

### Sample 266: manhattan_eval_00202 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00202.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00202_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.665 |
| Dice | 0.798 |
| BF1@2px | 0.639 |
| SkF1@1px | 0.341 |
| ASSD | 3.205 |
| HD95 | 12.042 |
| X-Corr | 0.802 |
| Y-Corr | 0.700 |
| ΔComp | 219 |
| ΔEnd | 32 |
| ΔJunc | 88 |
| ΔEuler | 219 |

---

### Sample 267: manhattan_eval_00203 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00203.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00203_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.437 |
| Dice | 0.608 |
| BF1@2px | 0.486 |
| SkF1@1px | 0.221 |
| ASSD | 4.426 |
| HD95 | 12.000 |
| X-Corr | 0.401 |
| Y-Corr | 0.356 |
| ΔComp | 232 |
| ΔEnd | 22 |
| ΔJunc | 51 |
| ΔEuler | 234 |

---

### Sample 268: manhattan_eval_00204 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00204.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00204_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.383 |
| Dice | 0.554 |
| BF1@2px | 0.495 |
| SkF1@1px | 0.218 |
| ASSD | 3.471 |
| HD95 | 11.000 |
| X-Corr | 0.257 |
| Y-Corr | 0.426 |
| ΔComp | 356 |
| ΔEnd | 18 |
| ΔJunc | 44 |
| ΔEuler | 354 |

---

### Sample 269: manhattan_eval_00205 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00205.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00205_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.462 |
| Dice | 0.632 |
| BF1@2px | 0.445 |
| SkF1@1px | 0.126 |
| ASSD | 3.661 |
| HD95 | 11.000 |
| X-Corr | 0.351 |
| Y-Corr | 0.375 |
| ΔComp | 289 |
| ΔEnd | 22 |
| ΔJunc | 25 |
| ΔEuler | 290 |

---

### Sample 270: manhattan_eval_00206 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00206.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00206_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.460 |
| Dice | 0.630 |
| BF1@2px | 0.450 |
| SkF1@1px | 0.117 |
| ASSD | 3.593 |
| HD95 | 11.000 |
| X-Corr | 0.288 |
| Y-Corr | 0.254 |
| ΔComp | 236 |
| ΔEnd | 16 |
| ΔJunc | 87 |
| ΔEuler | 235 |

---

### Sample 271: manhattan_eval_00207 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00207.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00207_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.497 |
| Dice | 0.664 |
| BF1@2px | 0.684 |
| SkF1@1px | 0.594 |
| ASSD | 3.057 |
| HD95 | 15.000 |
| X-Corr | 0.790 |
| Y-Corr | 0.657 |
| ΔComp | 397 |
| ΔEnd | 28 |
| ΔJunc | 6 |
| ΔEuler | 397 |

---

### Sample 272: manhattan_eval_00208 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00208.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00208_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.328 |
| Dice | 0.494 |
| BF1@2px | 0.368 |
| SkF1@1px | 0.143 |
| ASSD | 4.945 |
| HD95 | 24.000 |
| X-Corr | 0.672 |
| Y-Corr | 0.182 |
| ΔComp | 408 |
| ΔEnd | 47 |
| ΔJunc | 7 |
| ΔEuler | 409 |

---

### Sample 273: manhattan_eval_00209 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00209.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00209_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.408 |
| Dice | 0.580 |
| BF1@2px | 0.377 |
| SkF1@1px | 0.202 |
| ASSD | 3.943 |
| HD95 | 12.000 |
| X-Corr | 0.638 |
| Y-Corr | 0.562 |
| ΔComp | 330 |
| ΔEnd | 15 |
| ΔJunc | 58 |
| ΔEuler | 329 |

---

### Sample 274: manhattan_eval_00210 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00210.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00210_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.447 |
| Dice | 0.617 |
| BF1@2px | 0.474 |
| SkF1@1px | 0.242 |
| ASSD | 3.630 |
| HD95 | 12.000 |
| X-Corr | 0.747 |
| Y-Corr | 0.557 |
| ΔComp | 374 |
| ΔEnd | 31 |
| ΔJunc | 7 |
| ΔEuler | 374 |

---

### Sample 275: manhattan_eval_00211 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00211.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00211_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.443 |
| Dice | 0.614 |
| BF1@2px | 0.475 |
| SkF1@1px | 0.230 |
| ASSD | 3.692 |
| HD95 | 14.000 |
| X-Corr | 0.307 |
| Y-Corr | 0.159 |
| ΔComp | 230 |
| ΔEnd | 27 |
| ΔJunc | 90 |
| ΔEuler | 230 |

---

### Sample 276: manhattan_eval_00212 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00212.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00212_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.557 |
| Dice | 0.715 |
| BF1@2px | 0.667 |
| SkF1@1px | 0.575 |
| ASSD | 2.736 |
| HD95 | 10.000 |
| X-Corr | 0.316 |
| Y-Corr | 0.725 |
| ΔComp | 319 |
| ΔEnd | 42 |
| ΔJunc | 4 |
| ΔEuler | 319 |

---

### Sample 277: manhattan_eval_00213 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00213.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00213_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.484 |
| Dice | 0.653 |
| BF1@2px | 0.507 |
| SkF1@1px | 0.297 |
| ASSD | 3.018 |
| HD95 | 8.000 |
| X-Corr | 0.641 |
| Y-Corr | 0.434 |
| ΔComp | 299 |
| ΔEnd | 34 |
| ΔJunc | 44 |
| ΔEuler | 299 |

---

### Sample 278: manhattan_eval_00214 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00214.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00214_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.507 |
| Dice | 0.672 |
| BF1@2px | 0.585 |
| SkF1@1px | 0.585 |
| ASSD | 3.967 |
| HD95 | 18.605 |
| X-Corr | 0.079 |
| Y-Corr | 0.760 |
| ΔComp | 361 |
| ΔEnd | 28 |
| ΔJunc | 24 |
| ΔEuler | 360 |

---

### Sample 279: manhattan_eval_00215 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00215.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00215_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.367 |
| Dice | 0.537 |
| BF1@2px | 0.483 |
| SkF1@1px | 0.191 |
| ASSD | 4.512 |
| HD95 | 19.000 |
| X-Corr | 0.758 |
| Y-Corr | 0.360 |
| ΔComp | 364 |
| ΔEnd | 23 |
| ΔJunc | 7 |
| ΔEuler | 363 |

---

### Sample 280: manhattan_eval_00216 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00216.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00216_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.539 |
| Dice | 0.701 |
| BF1@2px | 0.386 |
| SkF1@1px | 0.118 |
| ASSD | 4.098 |
| HD95 | 11.402 |
| X-Corr | 0.071 |
| Y-Corr | 0.413 |
| ΔComp | 212 |
| ΔEnd | 21 |
| ΔJunc | 76 |
| ΔEuler | 213 |

---

### Sample 281: manhattan_eval_00217 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00217.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00217_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.319 |
| Dice | 0.483 |
| BF1@2px | 0.434 |
| SkF1@1px | 0.214 |
| ASSD | 4.059 |
| HD95 | 15.811 |
| X-Corr | 0.388 |
| Y-Corr | 0.412 |
| ΔComp | 378 |
| ΔEnd | 24 |
| ΔJunc | 19 |
| ΔEuler | 378 |

---

### Sample 282: manhattan_eval_00218 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00218.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00218_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.467 |
| Dice | 0.637 |
| BF1@2px | 0.525 |
| SkF1@1px | 0.232 |
| ASSD | 2.904 |
| HD95 | 8.602 |
| X-Corr | 0.537 |
| Y-Corr | 0.384 |
| ΔComp | 265 |
| ΔEnd | 18 |
| ΔJunc | 11 |
| ΔEuler | 265 |

---

### Sample 283: manhattan_eval_00219 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00219.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00219_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.426 |
| Dice | 0.597 |
| BF1@2px | 0.439 |
| SkF1@1px | 0.189 |
| ASSD | 3.547 |
| HD95 | 11.000 |
| X-Corr | 0.556 |
| Y-Corr | 0.203 |
| ΔComp | 243 |
| ΔEnd | 13 |
| ΔJunc | 9 |
| ΔEuler | 244 |

---

### Sample 284: manhattan_eval_00220 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00220.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00220_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.435 |
| Dice | 0.607 |
| BF1@2px | 0.336 |
| SkF1@1px | 0.158 |
| ASSD | 4.180 |
| HD95 | 14.000 |
| X-Corr | 0.578 |
| Y-Corr | 0.303 |
| ΔComp | 257 |
| ΔEnd | 21 |
| ΔJunc | 77 |
| ΔEuler | 257 |

---

### Sample 285: manhattan_eval_00221 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00221.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00221_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.415 |
| Dice | 0.587 |
| BF1@2px | 0.402 |
| SkF1@1px | 0.268 |
| ASSD | 3.909 |
| HD95 | 12.000 |
| X-Corr | 0.499 |
| Y-Corr | 0.465 |
| ΔComp | 403 |
| ΔEnd | 23 |
| ΔJunc | 9 |
| ΔEuler | 403 |

---

### Sample 286: manhattan_eval_00222 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00222.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00222_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.512 |
| Dice | 0.677 |
| BF1@2px | 0.510 |
| SkF1@1px | 0.221 |
| ASSD | 3.350 |
| HD95 | 10.000 |
| X-Corr | 0.304 |
| Y-Corr | 0.595 |
| ΔComp | 242 |
| ΔEnd | 23 |
| ΔJunc | 61 |
| ΔEuler | 243 |

---

### Sample 287: manhattan_eval_00223 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00223.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00223_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.402 |
| Dice | 0.573 |
| BF1@2px | 0.548 |
| SkF1@1px | 0.387 |
| ASSD | 3.514 |
| HD95 | 12.050 |
| X-Corr | 0.129 |
| Y-Corr | 0.487 |
| ΔComp | 392 |
| ΔEnd | 22 |
| ΔJunc | 4 |
| ΔEuler | 392 |

---

### Sample 288: manhattan_eval_00224 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00224.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00224_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.459 |
| Dice | 0.629 |
| BF1@2px | 0.423 |
| SkF1@1px | 0.138 |
| ASSD | 4.160 |
| HD95 | 12.000 |
| X-Corr | 0.594 |
| Y-Corr | 0.531 |
| ΔComp | 320 |
| ΔEnd | 23 |
| ΔJunc | 23 |
| ΔEuler | 321 |

---

### Sample 289: manhattan_eval_00225 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00225.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00225_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.477 |
| Dice | 0.646 |
| BF1@2px | 0.468 |
| SkF1@1px | 0.271 |
| ASSD | 3.268 |
| HD95 | 9.000 |
| X-Corr | 0.628 |
| Y-Corr | 0.386 |
| ΔComp | 291 |
| ΔEnd | 18 |
| ΔJunc | 15 |
| ΔEuler | 291 |

---

### Sample 290: manhattan_eval_00226 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00226.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00226_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.454 |
| Dice | 0.625 |
| BF1@2px | 0.473 |
| SkF1@1px | 0.233 |
| ASSD | 4.145 |
| HD95 | 13.162 |
| X-Corr | 0.636 |
| Y-Corr | 0.531 |
| ΔComp | 378 |
| ΔEnd | 23 |
| ΔJunc | 32 |
| ΔEuler | 378 |

---

### Sample 291: manhattan_eval_00227 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00227.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00227_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.517 |
| Dice | 0.681 |
| BF1@2px | 0.628 |
| SkF1@1px | 0.399 |
| ASSD | 2.909 |
| HD95 | 11.045 |
| X-Corr | -0.362 |
| Y-Corr | 0.578 |
| ΔComp | 215 |
| ΔEnd | 18 |
| ΔJunc | 47 |
| ΔEuler | 216 |

---

### Sample 292: manhattan_eval_00228 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00228.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00228_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.402 |
| Dice | 0.573 |
| BF1@2px | 0.487 |
| SkF1@1px | 0.218 |
| ASSD | 3.888 |
| HD95 | 13.000 |
| X-Corr | 0.739 |
| Y-Corr | 0.246 |
| ΔComp | 372 |
| ΔEnd | 14 |
| ΔJunc | 8 |
| ΔEuler | 372 |

---

### Sample 293: manhattan_eval_00229 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00229.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00229_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.630 |
| Dice | 0.773 |
| BF1@2px | 0.684 |
| SkF1@1px | 0.590 |
| ASSD | 2.704 |
| HD95 | 11.000 |
| X-Corr | 0.655 |
| Y-Corr | 0.773 |
| ΔComp | 274 |
| ΔEnd | 20 |
| ΔJunc | 43 |
| ΔEuler | 273 |

---

### Sample 294: manhattan_eval_00230 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00230.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00230_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.556 |
| Dice | 0.715 |
| BF1@2px | 0.609 |
| SkF1@1px | 0.381 |
| ASSD | 3.528 |
| HD95 | 14.000 |
| X-Corr | 0.704 |
| Y-Corr | 0.736 |
| ΔComp | 278 |
| ΔEnd | 17 |
| ΔJunc | 51 |
| ΔEuler | 277 |

---

### Sample 295: manhattan_eval_00231 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00231.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00231_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.312 |
| Dice | 0.475 |
| BF1@2px | 0.359 |
| SkF1@1px | 0.128 |
| ASSD | 4.779 |
| HD95 | 18.000 |
| X-Corr | 0.148 |
| Y-Corr | 0.349 |
| ΔComp | 341 |
| ΔEnd | 21 |
| ΔJunc | 21 |
| ΔEuler | 342 |

---

### Sample 296: manhattan_eval_00232 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00232.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00232_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.404 |
| Dice | 0.575 |
| BF1@2px | 0.546 |
| SkF1@1px | 0.208 |
| ASSD | 3.315 |
| HD95 | 9.000 |
| X-Corr | 0.754 |
| Y-Corr | 0.292 |
| ΔComp | 303 |
| ΔEnd | 11 |
| ΔJunc | 27 |
| ΔEuler | 305 |

---

### Sample 297: manhattan_eval_00233 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00233.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00233_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.474 |
| Dice | 0.643 |
| BF1@2px | 0.606 |
| SkF1@1px | 0.138 |
| ASSD | 3.316 |
| HD95 | 12.000 |
| X-Corr | -0.022 |
| Y-Corr | 0.521 |
| ΔComp | 369 |
| ΔEnd | 20 |
| ΔJunc | 9 |
| ΔEuler | 369 |

---

### Sample 298: manhattan_eval_00234 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00234.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00234_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.471 |
| Dice | 0.640 |
| BF1@2px | 0.599 |
| SkF1@1px | 0.455 |
| ASSD | 3.014 |
| HD95 | 12.000 |
| X-Corr | 0.274 |
| Y-Corr | 0.748 |
| ΔComp | 385 |
| ΔEnd | 14 |
| ΔJunc | 14 |
| ΔEuler | 385 |

---

### Sample 299: manhattan_eval_00235 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00235.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00235_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.445 |
| Dice | 0.616 |
| BF1@2px | 0.418 |
| SkF1@1px | 0.233 |
| ASSD | 4.113 |
| HD95 | 16.000 |
| X-Corr | 0.623 |
| Y-Corr | 0.525 |
| ΔComp | 390 |
| ΔEnd | 31 |
| ΔJunc | 5 |
| ΔEuler | 390 |

---

### Sample 300: manhattan_eval_00236 (MH)

| Input (GT) | Output (Rendered) |
|------------|-------------------|
| ![In](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00236.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00236_rendered.png) |

| Metric | Value |
|--------|-------|
| IoU | 0.386 |
| Dice | 0.557 |
| BF1@2px | 0.461 |
| SkF1@1px | 0.085 |
| ASSD | 3.492 |
| HD95 | 9.000 |
| X-Corr | 0.159 |
| Y-Corr | 0.279 |
| ΔComp | 308 |
| ΔEnd | 19 |
| ΔJunc | 1 |
| ΔEuler | 308 |

---

