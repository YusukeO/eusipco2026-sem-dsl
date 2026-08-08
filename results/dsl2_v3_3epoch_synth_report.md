# Synthetic v3 Evaluation Report

Generated: 2025-12-25 15:37:22

## Summary

- **Model**: DSL2 v3 (Qwen3-VL-8B)
- **Dataset**: Synthetic v3 Eval
- **Total Samples**: 300
- **Execution Rate**: 0.00%
- **Samples Analyzed**: 273

### Aggregate Metrics

| Metric | Mean | Std |
|--------|------|-----|
| IOU | 0.5270 | 0.1377 |
| DICE | 0.6794 | 0.1227 |
| BOUNDARY_F1 | 0.5820 | 0.1593 |
| SKELETON_F1 | 0.4620 | 0.2112 |
| ASSD | 3.3772 | 4.4040 |
| HD95 | 15.3624 | 15.5776 |

### Successful Executions (273 samples)

| Metric | Mean |
|--------|------|
| IOU | 0.5270 |
| DICE | 0.6794 |
| BOUNDARY_F1 | 0.5820 |
| SKELETON_F1 | 0.4620 |

## Per-Sample Results (273 samples)

### Sample 1: vertical_eval_00000

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00000_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.0328 |
| DICE | 0.0635 |
| BOUNDARY_F1 | 0.0823 |
| SKELETON_F1 | 0.0492 |
| ASSD | 23.1442 |
| HD95 | 88.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 9 0 9  0 0  0 0  SEGMENTS 0 256
WIRE2 26 0 9  0 0  0 0  SEGMENTS 0 256
WIRE2 43 0 9  0 0  0 0  SEGMENTS 0 256
WIRE2 60 0 11  0 0  0 0  SEGMENTS 0 256
WIRE2 77 0 12  0 0  42 16  SEGMENTS 0 151 151 0 105
VIA 94 0 8
WIRE2 94 0 8  0 0  48 10  SEGMENTS 0 117 13 10 102
VIA 111 159 9
WIRE2 128 0 12  0 0  0 0  SEGMENTS 0 256
WIRE2 145 0 11  0 0  45 16  SEGMENTS 0 65 10 11 195
WIRE2 162 0 8  0 0  45 14  SEGMENTS 0 153 12 10 103
WIRE2 179 0 7  0 0  0 0  SEGMENTS 0 256
WIRE2 196 0 12  0 0  0 0  SEGMENTS 0 256
WIRE2 213 0 8  0 0  0 0  SEGMENTS 0 256
WIRE2 230 0 12  0 0  0 0  SEGMENTS 0 256
WIRE2 246 0 10  0 0  0 0  SEGMENTS 0 256
```
</details>

---

### Sample 2: vertical_eval_00001

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00001_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3433 |
| DICE | 0.5111 |
| BOUNDARY_F1 | 0.6090 |
| SKELETON_F1 | 0.2184 |
| ASSD | 2.2204 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 8 209 8
VIA 24 170 7
VIA 24 73 10
VIA 24 91 9
WIRE2 40 0 10  0 0  0 0  V 256
WIRE2 56 0 11  0 0  0 0  V 256
WIRE2 72 0 8  0 0  0 0  V 256
VIA 88 83 4
VIA 88 38 10
WIRE2 104 0 11  0 0  0 0  V 256
WIRE2 120 0 7  0 0  0 0  V 256
WIRE2 136 0 7  0 0  46 11  V 67
WIRE2 136 74 7  46 11  0 0  V 182
WIRE2 152 0 7  0 0  0 0  V 256
WIRE2 168 0 7  0 0  0 0  V 256
WIRE2 184 0 7  0 0  0 0  V 256
WIRE2 200 0 11  0 0  0 0  V 256
WIRE2 216 0 12  0 0  0 0  V 256
WIRE2 232 0 7  0 0  0 0  V 256
WIRE2 246 0 7  0 0  46 12  V 71
```
</details>

---

### Sample 3: vertical_eval_00002

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00002_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3899 |
| DICE | 0.5611 |
| BOUNDARY_F1 | 0.5796 |
| SKELETON_F1 | 0.2743 |
| ASSD | 2.8891 |
| HD95 | 15.2643 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 9 0 10  0 0  45 14  V 171
WIRE2 9 181 10  45 14  0 0  V 75
WIRE2 27 0 9  0 0  0 0  V 256
VIA 45 87 8
WIRE2 63 0 10  0 0  0 0  V 256
WIRE2 81 0 11  0 0  47 16  V 101
WIRE2 99 0 9  0 0  0 0  V 256
WIRE2 117 0 10  0 0  45 13  V 76
WIRE2 117 86 10  45 13  0 0  V 170
VIA 135 87 7
VIA 135 243 9
WIRE2 153 0 9  0 0  0 0  V 256
WIRE2 171 0 7  0 0  0 0  V 256
VIA 182 169 6
VIA 200 99 10
VIA 211 33 8
WIRE2 229 0 11  0 0  0 0  V 256
WIRE2 246 0 13  0 0  43 16  V 63
WIRE2 246 76 13  43 16  0 0  V 180
```
</details>

---

### Sample 4: vertical_eval_00004

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00004_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3459 |
| DICE | 0.5140 |
| BOUNDARY_F1 | 0.3693 |
| SKELETON_F1 | 0.1847 |
| ASSD | 3.9470 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 11 70 9
VIA 11 97 4
VIA 11 50 5
WIRE2 32 0 7  0 0  0 0  V 256
VIA 53 182 8
VIA 53 235 5
VIA 74 215 10
VIA 74 228 10
VIA 74 12 7
VIA 95 88 10
VIA 116 188 6
WIRE2 137 0 7  0 0  0 0  V 256
VIA 158 181 4
VIA 158 19 8
VIA 158 160 8
WIRE2 179 0 9  0 0  0 0  V 256
WIRE2 200 0 13  0 0  0 0  V 256
WIRE2 221 0 13  0 0  0 0  V 256
VIA 242 142 5
VIA 242 200 5
```
</details>

---

### Sample 5: vertical_eval_00006

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00006_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3672 |
| DICE | 0.5371 |
| BOUNDARY_F1 | 0.6077 |
| SKELETON_F1 | 0.3182 |
| ASSD | 2.4987 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 241 6
VIA 9 29 6
VIA 9 125 4
WIRE2 26 0 8  0 0  48 11  V 126
WIRE2 26 134 8  48 11  0 0  V 122
WIRE2 43 0 7  0 0  0 0  V 256
WIRE2 60 0 9  0 0  0 0  V 256
WIRE2 77 0 9  0 0  0 0  V 256
WIRE2 94 0 7  0 0  0 0  V 256
WIRE2 111 0 8  0 0  45 10  V 106
VIA 128 151 8
WIRE2 145 0 7  0 0  0 0  V 256
WIRE2 162 0 9  0 0  0 0  V 256
WIRE2 179 0 11  0 0  0 0  V 256
VIA 196 147 9
VIA 213 146 9
WIRE2 230 0 8  0 0  0 0  V 256
VIA 246 200 6
```
</details>

---

### Sample 6: vertical_eval_00007

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00007_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4151 |
| DICE | 0.5867 |
| BOUNDARY_F1 | 0.5403 |
| SKELETON_F1 | 0.3167 |
| ASSD | 2.8145 |
| HD95 | 8.9693 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 221 9
VIA 9 79 10
WIRE2 31 0 11  0 0  0 0  V 256
WIRE2 53 0 12  0 0  0 0  V 256
WIRE2 75 0 8  0 0  0 0  V 256
WIRE2 97 0 7  0 0  0 0  V 256
WIRE2 119 0 13  0 0  0 0  V 256
WIRE2 141 0 13  0 0  0 0  V 256
WIRE2 163 0 7  0 0  0 0  V 256
WIRE2 185 0 9  0 0  0 0  V 256
VIA 207 165 6
VIA 207 211 5
VIA 207 17 10
WIRE2 229 0 12  0 0  0 0  V 256
WIRE2 246 0 11  0 0  46 14  V 57
```
</details>

---

### Sample 7: vertical_eval_00011

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00011_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8775 |
| DICE | 0.9348 |
| BOUNDARY_F1 | 0.9255 |
| SKELETON_F1 | 0.8832 |
| ASSD | 0.9584 |
| HD95 | 6.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 20 152 8
VIA 20 159 4
VIA 20 146 7
WIRE2 48 0 9  0 0  0 0  V 256
WIRE2 76 0 8  0 0  0 0  V 256
WIRE2 104 0 8  0 0  44 12  V 163
WIRE2 104 171 8  44 12  0 0  V 85
WIRE2 132 0 12  0 0  0 0  V 256
VIA 160 40 6
VIA 160 15 6
WIRE2 188 0 11  0 0  0 0  V 256
WIRE2 216 0 9  0 0  46 14  V 59
WIRE2 216 68 9  46 14  0 0  V 188
WIRE2 244 0 11  0 0  0 0  V 256
```
</details>

---

### Sample 8: vertical_eval_00013

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00013_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4084 |
| DICE | 0.5800 |
| BOUNDARY_F1 | 0.4976 |
| SKELETON_F1 | 0.2138 |
| ASSD | 3.0777 |
| HD95 | 9.0498 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 192 9
WIRE2 26 0 7  0 0  47 11  V 139
WIRE2 43 0 13  0 0  0 0  V 256
VIA 60 225 5
WIRE2 77 0 10  0 0  44 15  V 160
WIRE2 94 0 12  0 0  0 0  V 256
VIA 111 124 7
WIRE2 128 0 7  0 0  0 0  V 256
VIA 145 138 4
VIA 145 75 10
WIRE2 162 0 13  0 0  0 0  V 256
WIRE2 179 0 8  0 0  0 0  V 256
VIA 196 196 9
VIA 213 72 10
VIA 230 182 9
WIRE2 246 0 12  0 0  0 0  V 256
```
</details>

---

### Sample 9: vertical_eval_00014

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00014_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3900 |
| DICE | 0.5611 |
| BOUNDARY_F1 | 0.3792 |
| SKELETON_F1 | 0.2240 |
| ASSD | 3.0024 |
| HD95 | 6.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 12 0 7  0 0  0 0  V 256
WIRE2 34 0 10  0 0  47 13  V 76
WIRE2 56 0 8  0 0  45 12  V 80
WIRE2 56 88 8  45 12  0 0  V 168
WIRE2 78 0 12  0 0  0 0  V 256
WIRE2 100 0 7  0 0  0 0  V 256
WIRE2 122 0 10  0 0  47 14  V 76
WIRE2 122 86 10  47 14  0 0  V 170
WIRE2 144 0 9  0 0  0 0  V 256
WIRE2 166 0 11  0 0  0 0  V 256
WIRE2 188 0 10  0 0  49 15  V 180
WIRE2 210 0 9  0 0  0 0  V 256
WIRE2 232 0 11  0 0  0 0  V 256
WIRE2 246 0 11  0 0  0 0  V 256
```
</details>

---

### Sample 10: vertical_eval_00017

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00017.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00017_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7235 |
| DICE | 0.8396 |
| BOUNDARY_F1 | 0.9149 |
| SKELETON_F1 | 0.8708 |
| ASSD | 2.0279 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 126 7
WIRE2 29 0 13  0 0  0 0  V 256
WIRE2 48 0 9  0 0  0 0  V 256
WIRE2 67 0 11  0 0  0 0  V 256
VIA 86 185 7
WIRE2 105 0 13  0 0  0 0  V 256
WIRE2 124 0 10  0 0  0 0  V 256
WIRE2 143 0 7  0 0  46 11  V 167
VIA 162 213 5
VIA 162 84 7
WIRE2 181 0 13  0 0  0 0  V 256
VIA 200 243 8
VIA 200 137 4
VIA 200 126 4
VIA 219 17 7
WIRE2 238 0 12  0 0  46 15  V 172
```
</details>

---

### Sample 11: vertical_eval_00018

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00018.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00018_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5772 |
| DICE | 0.7319 |
| BOUNDARY_F1 | 0.4327 |
| SKELETON_F1 | 0.3382 |
| ASSD | 3.2693 |
| HD95 | 13.9749 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 24 26 6
WIRE2 58 0 12  0 0  0 0  V 256
WIRE2 92 0 11  0 0  0 0  V 256
WIRE2 126 0 11  0 0  0 0  V 256
VIA 160 162 9
VIA 160 162 9
VIA 160 174 9
WIRE2 184 0 9  0 0  0 0  V 256
VIA 218 99 5
VIA 218 151 4
VIA 218 167 5
WIRE2 242 0 10  0 0  0 0  V 256
```
</details>

---

### Sample 12: vertical_eval_00024

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00024.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00024_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4665 |
| DICE | 0.6363 |
| BOUNDARY_F1 | 0.5870 |
| SKELETON_F1 | 0.3590 |
| ASSD | 2.1683 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 10 0 13  0 0  0 0  V 256
WIRE2 26 0 7  0 0  0 0  V 256
WIRE2 42 0 12  0 0  0 0  V 256
WIRE2 58 0 12  0 0  0 0  V 256
WIRE2 74 0 10  0 0  0 0  V 256
WIRE2 90 0 10  0 0  0 0  V 256
WIRE2 106 0 10  0 0  0 0  V 256
WIRE2 122 0 10  0 0  0 0  V 256
WIRE2 138 0 12  0 0  0 0  V 256
VIA 154 78 10
VIA 154 138 10
WIRE2 170 0 9  0 0  48 14  V 198
WIRE2 170 207 9  48 14  0 0  V 49
VIA 186 60 4
WIRE2 202 0 7  0 0  0 0  V 256
VIA 218 144 7
VIA 218 50 7
WIRE2 234 0 11  0 0  0 0  V 256
```
</details>

---

### Sample 13: vertical_eval_00026

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00026.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00026_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3448 |
| DICE | 0.5128 |
| BOUNDARY_F1 | 0.3333 |
| SKELETON_F1 | 0.0382 |
| ASSD | 3.8862 |
| HD95 | 14.3663 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 34 6
VIA 28 233 7
VIA 23 209 8
VIA 42 45 10
VIA 42 121 6
VIA 42 85 10
VIA 61 215 9
VIA 61 106 9
VIA 61 126 8
VIA 70 177 6
VIA 70 49 5
VIA 70 18 10
VIA 89 12 10
VIA 89 11 9
VIA 89 131 7
WIRE2 108 0 10  0 0  0 0  V 256
VIA 127 110 4
VIA 127 149 8
VIA 127 95 10
WIRE2 146 0 12  0 0  0 0  V 256
WIRE2 165 0 10  0 0  0 0  V 256
VIA 184 160 8
VIA 184 121 8
VIA 203 190 9
VIA 203 20 8
VIA 222 86 10
VIA 222 87 7
VIA 222 132 5
WIRE2 241 0 7  0 0  0 0  V 256
VIA 246 111 8
VIA 246 224 10
```
</details>

---

### Sample 14: vertical_eval_00029

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00029.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00029_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.2022 |
| DICE | 0.3364 |
| BOUNDARY_F1 | 0.4219 |
| SKELETON_F1 | 0.0490 |
| ASSD | 3.1492 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 68 9
VIA 9 31 6
VIA 9 178 4
VIA 29 12 2
VIA 29 64 10
VIA 29 25 2
WIRE2 49 73 4  0 0  0 0  V 256
VIA 49 175 4
WIRE2 69 0 10  0 0  0 0  V 256
VIA 89 207 5
VIA 89 216 7
WIRE2 109 0 7  0 0  0 0  V 256
WIRE2 129 0 11  0 0  0 0  V 256
WIRE2 149 0 7  0 0  0 0  V 256
WIRE2 169 0 10  0 0  0 0  V 256
WIRE2 189 0 13  0 0  0 0  V 256
WIRE2 209 0 7  0 0  0 0  V 256
WIRE2 229 143 9  0 0  43 13  V 113
VIA 242 207 8
VIA 242 164 10
```
</details>

---

### Sample 15: vertical_eval_00030

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00030.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00030_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8192 |
| DICE | 0.9006 |
| BOUNDARY_F1 | 0.9166 |
| SKELETON_F1 | 0.8587 |
| ASSD | 1.2848 |
| HD95 | 11.1882 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 112 5
VIA 9 17 9
VIA 234 46 5
WIRE2 28 0 11  0 0  46 13  V 145
WIRE2 28 156 11  46 13  0 0  V 100
VIA 47 137 7
WIRE2 66 0 7  0 0  0 0  V 256
VIA 85 106 5
VIA 85 111 7
VIA 104 182 7
WIRE2 123 0 8  0 0  0 0  V 256
WIRE2 142 0 8  0 0  42 12  V 60
VIA 161 11 8
VIA 161 61 8
WIRE2 180 0 7  0 0  0 0  V 256
WIRE2 199 0 9  0 0  0 0  V 256
WIRE2 218 0 10  0 0  0 0  V 256
```
</details>

---

### Sample 16: vertical_eval_00031

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00031.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00031_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4622 |
| DICE | 0.6322 |
| BOUNDARY_F1 | 0.4260 |
| SKELETON_F1 | 0.2355 |
| ASSD | 3.5124 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 183 10
VIA 9 23 6
VIA 31 25 10
WIRE2 31 0 12  0 0  0 0  V 256
VIA 53 144 7
VIA 53 145 7
VIA 75 135 8
VIA 75 243 9
VIA 97 17 6
VIA 97 78 10
VIA 97 91 5
WIRE2 119 0 10  0 0  0 0  V 256
VIA 141 96 5
VIA 163 42 7
VIA 163 176 8
VIA 163 64 8
VIA 185 103 5
VIA 185 34 10
WIRE2 207 0 12  0 0  0 0  V 256
VIA 229 69 10
VIA 245 148 6
```
</details>

---

### Sample 17: vertical_eval_00032

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00032.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00032_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7966 |
| DICE | 0.8868 |
| BOUNDARY_F1 | 0.8807 |
| SKELETON_F1 | 0.7924 |
| ASSD | 2.2095 |
| HD95 | 22.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 24 140 8
VIA 24 121 8
VIA 56 67 6
WIRE2 88 0 7  0 0  0 0  V 256
WIRE2 120 0 8  0 0  49 11  V 91
WIRE2 152 0 9  0 0  0 0  V 256
WIRE2 184 0 8  0 0  0 0  V 256
VIA 216 176 5
VIA 216 33 6
VIA 216 55 8
WIRE2 246 0 11  0 0  0 0  V 256
```
</details>

---

### Sample 18: vertical_eval_00034

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00034.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00034_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.1658 |
| DICE | 0.2845 |
| BOUNDARY_F1 | 0.2515 |
| SKELETON_F1 | 0.0497 |
| ASSD | 8.6640 |
| HD95 | 38.0132 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 208 5
VIA 9 226 7
VIA 9 179 6
VIA 42 12 10
VIA 42 124 8
VIA 42 12 8
VIA 55 207 7
VIA 55 219 5
VIA 68 172 9
VIA 81 213 7
VIA 94 116 8
VIA 94 66 4
VIA 107 109 8
VIA 120 14 11
VIA 133 22 10
VIA 133 212 11
VIA 146 195 10
VIA 159 188 10
VIA 172 12 12
VIA 185 106 10
VIA 185 12 10
VIA 198 108 9
VIA 198 12 11
VIA 198 116 9
VIA 211 52 9
VIA 211 39 6
VIA 224 149 6
VIA 237 246 4
VIA 237 80 8
VIA 237 41 6
```
</details>

---

### Sample 19: vertical_eval_00035

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00035.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00035_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3230 |
| DICE | 0.4883 |
| BOUNDARY_F1 | 0.5850 |
| SKELETON_F1 | 0.2796 |
| ASSD | 2.2802 |
| HD95 | 6.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 13 0 13  0 0  0 0  V 256
WIRE2 34 0 13  0 0  0 0  V 256
WIRE2 55 0 10  0 0  0 0  V 256
WIRE2 76 0 7  0 0  48 10  V 91
WIRE2 76 98 7  48 10  0 0  V 158
WIRE2 97 0 7  0 0  0 0  V 256
WIRE2 118 0 7  0 0  0 0  V 256
WIRE2 139 0 12  0 0  0 0  V 256
WIRE2 160 0 13  0 0  0 0  V 256
WIRE2 181 0 7  0 0  0 0  V 256
WIRE2 202 0 7  0 0  0 0  V 256
WIRE2 223 0 8  0 0  0 0  V 256
WIRE2 244 0 11  0 0  0 0  V 256
```
</details>

---

### Sample 20: vertical_eval_00036

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00036.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00036_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8009 |
| DICE | 0.8894 |
| BOUNDARY_F1 | 0.9492 |
| SKELETON_F1 | 0.8933 |
| ASSD | 1.1243 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 15 236 8
VIA 15 104 8
VIA 15 59 8
WIRE2 40 0 8  0 0  0 0  V 256
WIRE2 65 0 8  0 0  0 0  V 256
WIRE2 90 0 8  0 0  0 0  V 256
WIRE2 115 0 8  0 0  0 0  V 256
WIRE2 140 0 7  0 0  0 0  V 256
WIRE2 165 0 8  0 0  0 0  V 256
WIRE2 190 0 7  0 0  49 10  V 155
WIRE2 190 162 7  49 10  0 0  V 94
VIA 215 12 8
VIA 215 210 6
WIRE2 240 0 7  0 0  47 11  V 92
WIRE2 240 99 7  47 11  0 0  V 157
```
</details>

---

### Sample 21: vertical_eval_00040

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/vertical_stripe/vertical_eval_00040.png) | ![Out](dsl2_v3_synth_l2/rendered/vertical_eval_00040_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.2965 |
| DICE | 0.4574 |
| BOUNDARY_F1 | 0.4641 |
| SKELETON_F1 | 0.2989 |
| ASSD | 4.3746 |
| HD95 | 24.3516 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
VIA 9 14 7
VIA 40 145 6
VIA 25 192 9
VIA 58 25 11
WIRE2 81 0 7  0 0  0 0  V 256
WIRE2 104 0 10  0 0  46 14  V 139
VIA 104 156 5
VIA 127 84 4
WIRE2 127 0 13  0 0  0 0  V 256
VIA 150 221 6
VIA 150 93 5
VIA 150 238 10
VIA 150 182 10
VIA 150 182 10
VIA 173 184 9
WIRE2 196 0 11  0 0  46 15  V 159
VIA 219 104 6
VIA 219 189 4
VIA 219 104 5
VIA 242 235 10
VIA 242 123 7
VIA 242 152 10
VIA 242 9 5
```
</details>

---

### Sample 22: horizontal_eval_00000

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00000_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8702 |
| DICE | 0.9306 |
| BOUNDARY_F1 | 0.9020 |
| SKELETON_F1 | 0.7978 |
| ASSD | 1.9986 |
| HD95 | 23.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 32 11  0 0  0 0  H 256
WIRE2 0 96 7  0 0  0 0  H 256
WIRE2 0 192 12  0 0  0 0  H 256
WIRE2 0 224 10  0 0  0 0  H 256
```
</details>

---

### Sample 23: horizontal_eval_00001

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00001_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4824 |
| DICE | 0.6508 |
| BOUNDARY_F1 | 0.4920 |
| SKELETON_F1 | 0.2612 |
| ASSD | 2.7112 |
| HD95 | 6.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 17 8  0 0  0 0  H 256
WIRE2 0 34 11  0 0  0 0  H 256
WIRE2 0 51 7  0 0  0 0  H 256
WIRE2 0 68 12  0 0  0 0  H 256
WIRE2 0 85 8  0 0  0 0  H 256
WIRE2 0 119 9  0 0  0 0  H 256
WIRE2 0 142 12  0 0  0 0  H 256
WIRE2 0 159 13  0 0  0 0  H 256
WIRE2 0 176 8  0 0  0 0  H 256
WIRE2 0 193 7  0 0  0 0  H 256
WIRE2 0 210 12  0 0  0 0  H 256
WIRE2 0 227 11  0 0  0 0  H 256
```
</details>

---

### Sample 24: horizontal_eval_00002

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00002_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.9013 |
| DICE | 0.9481 |
| BOUNDARY_F1 | 0.9813 |
| SKELETON_F1 | 0.9460 |
| ASSD | 0.6015 |
| HD95 | 1.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 21 7  0 0  0 0  H 256
WIRE2 0 42 10  0 0  0 0  H 256
WIRE2 0 63 8  0 0  0 0  H 256
WIRE2 0 84 11  0 0  0 0  H 256
WIRE2 0 105 12  0 0  0 0  H 256
WIRE2 0 126 11  0 0  0 0  H 256
WIRE2 0 147 10  0 0  0 0  H 256
WIRE2 0 168 11  0 0  0 0  H 256
WIRE2 0 189 11  0 0  0 0  H 256
WIRE2 0 210 12  0 0  0 0  H 256
WIRE2 0 231 7  0 0  0 0  H 256
```
</details>

---

### Sample 25: horizontal_eval_00003

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00003.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00003_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8635 |
| DICE | 0.9268 |
| BOUNDARY_F1 | 0.9370 |
| SKELETON_F1 | 0.8603 |
| ASSD | 1.8106 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 25 8  0 0  0 0  H 256
WIRE2 0 50 11  0 0  0 0  H 256
WIRE2 0 100 11  0 0  0 0  H 256
WIRE2 0 125 7  0 0  0 0  H 256
WIRE2 0 150 10  0 0  0 0  H 256
WIRE2 0 175 9  0 0  0 0  H 256
```
</details>

---

### Sample 26: horizontal_eval_00004

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00004_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8724 |
| DICE | 0.9318 |
| BOUNDARY_F1 | 0.9393 |
| SKELETON_F1 | 0.8694 |
| ASSD | 1.1847 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 32 13  0 0  0 0  H 256
WIRE2 0 96 9  0 0  0 0  H 256
WIRE2 0 128 8  0 0  0 0  H 256
WIRE2 0 160 7  0 0  0 0  H 256
WIRE2 0 192 10  0 0  0 0  H 256
WIRE2 0 224 11  0 0  0 0  H 256
```
</details>

---

### Sample 27: horizontal_eval_00005

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00005.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00005_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6279 |
| DICE | 0.7714 |
| BOUNDARY_F1 | 0.5285 |
| SKELETON_F1 | 0.4152 |
| ASSD | 2.4020 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 22 12  0 0  0 0  H 256
WIRE2 0 46 8  0 0  0 0  H 256
WIRE2 0 68 12  0 0  0 0  H 256
WIRE2 0 90 13  0 0  0 0  H 256
WIRE2 0 112 9  0 0  0 0  H 256
WIRE2 0 134 11  0 0  0 0  H 256
WIRE2 0 156 8  0 0  0 0  H 256
WIRE2 0 180 8  0 0  0 0  H 256
WIRE2 0 202 10  0 0  0 0  H 256
```
</details>

---

### Sample 28: horizontal_eval_00006

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00006_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8617 |
| DICE | 0.9257 |
| BOUNDARY_F1 | 0.9497 |
| SKELETON_F1 | 0.8879 |
| ASSD | 1.0708 |
| HD95 | 8.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 32 13  0 0  0 0  H 256
WIRE2 0 64 7  0 0  0 0  H 256
WIRE2 0 96 7  0 0  0 0  H 256
WIRE2 0 128 11  0 0  0 0  H 256
WIRE2 0 160 8  0 0  0 0  H 256
WIRE2 0 192 13  0 0  0 0  H 256
WIRE2 0 224 7  0 0  0 0  H 256
```
</details>

---

### Sample 29: horizontal_eval_00007

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00007_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8751 |
| DICE | 0.9334 |
| BOUNDARY_F1 | 0.9315 |
| SKELETON_F1 | 0.8495 |
| ASSD | 1.9361 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 28 9  0 0  0 0  H 256
WIRE2 0 56 10  0 0  0 0  H 256
WIRE2 0 84 9  0 0  0 0  H 256
WIRE2 0 112 11  0 0  0 0  H 256
WIRE2 0 140 8  0 0  0 0  H 256
WIRE2 0 168 9  0 0  0 0  H 256
```
</details>

---

### Sample 30: horizontal_eval_00008

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00008.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00008_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.9017 |
| DICE | 0.9483 |
| BOUNDARY_F1 | 0.9623 |
| SKELETON_F1 | 0.9083 |
| ASSD | 0.6939 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 28 12  0 0  0 0  H 256
WIRE2 0 56 8  0 0  0 0  H 256
WIRE2 0 84 13  0 0  0 0  H 256
WIRE2 0 112 9  0 0  0 0  H 256
WIRE2 0 140 8  0 0  0 0  H 256
WIRE2 0 168 8  0 0  0 0  H 256
WIRE2 0 196 10  0 0  0 0  H 256
WIRE2 0 224 9  0 0  0 0  H 256
```
</details>

---

### Sample 31: horizontal_eval_00009

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00009.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00009_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.9110 |
| DICE | 0.9534 |
| BOUNDARY_F1 | 0.9752 |
| SKELETON_F1 | 0.9352 |
| ASSD | 0.5459 |
| HD95 | 2.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 23 12  0 0  0 0  H 256
WIRE2 0 46 9  0 0  0 0  H 256
WIRE2 0 69 10  0 0  0 0  H 256
WIRE2 0 92 9  0 0  0 0  H 256
WIRE2 0 115 10  0 0  0 0  H 256
WIRE2 0 138 10  0 0  0 0  H 256
WIRE2 0 161 12  0 0  0 0  H 256
WIRE2 0 184 8  0 0  0 0  H 256
WIRE2 0 207 7  0 0  0 0  H 256
WIRE2 0 230 7  0 0  0 0  H 256
```
</details>

---

### Sample 32: horizontal_eval_00010

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00010.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00010_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4769 |
| DICE | 0.6458 |
| BOUNDARY_F1 | 0.4980 |
| SKELETON_F1 | 0.3440 |
| ASSD | 4.3299 |
| HD95 | 33.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 82 13  0 0  0 0  H 256
WIRE2 0 113 12  0 0  0 0  H 256
WIRE2 0 144 7  0 0  0 0  H 256
WIRE2 0 175 12  0 0  0 0  H 256
WIRE2 0 199 7  0 0  0 0  H 256
```
</details>

---

### Sample 33: horizontal_eval_00011

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00011_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3967 |
| DICE | 0.5680 |
| BOUNDARY_F1 | 0.6040 |
| SKELETON_F1 | 0.1914 |
| ASSD | 2.3425 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 17 10  0 0  0 0  H 256
WIRE2 0 34 10  0 0  0 0  H 256
WIRE2 0 51 11  0 0  0 0  H 256
WIRE2 0 85 8  0 0  0 0  H 256
WIRE2 0 102 8  0 0  0 0  H 256
WIRE2 0 119 11  0 0  0 0  H 256
WIRE2 0 136 12  0 0  0 0  H 256
WIRE2 0 153 9  0 0  0 0  H 256
WIRE2 0 170 11  0 0  0 0  H 256
WIRE2 0 204 13  0 0  0 0  H 256
WIRE2 0 221 12  0 0  0 0  H 256
WIRE2 0 238 9  0 0  0 0  H 256
```
</details>

---

### Sample 34: horizontal_eval_00012

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00012.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00012_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.8964 |
| DICE | 0.9454 |
| BOUNDARY_F1 | 0.9877 |
| SKELETON_F1 | 0.9579 |
| ASSD | 0.5506 |
| HD95 | 1.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 18 7  0 0  0 0  H 256
WIRE2 0 36 10  0 0  0 0  H 256
WIRE2 0 54 11  0 0  0 0  H 256
WIRE2 0 72 12  0 0  0 0  H 256
WIRE2 0 90 7  0 0  0 0  H 256
WIRE2 0 108 7  0 0  0 0  H 256
WIRE2 0 126 10  0 0  0 0  H 256
WIRE2 0 144 8  0 0  0 0  H 256
WIRE2 0 162 11  0 0  0 0  H 256
WIRE2 0 180 8  0 0  0 0  H 256
WIRE2 0 198 7  0 0  0 0  H 256
WIRE2 0 216 13  0 0  0 0  H 256
WIRE2 0 234 11  0 0  0 0  H 256
```
</details>

---

### Sample 35: horizontal_eval_00013

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00013_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4643 |
| DICE | 0.6341 |
| BOUNDARY_F1 | 0.5913 |
| SKELETON_F1 | 0.5170 |
| ASSD | 2.1738 |
| HD95 | 5.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 21 7  0 0  0 0  H 256
WIRE2 0 39 7  0 0  0 0  H 256
WIRE2 0 57 10  0 0  0 0  H 256
WIRE2 0 75 9  0 0  0 0  H 256
WIRE2 0 93 11  0 0  0 0  H 256
WIRE2 0 111 12  0 0  0 0  H 256
WIRE2 0 147 12  0 0  0 0  H 256
WIRE2 0 165 11  0 0  0 0  H 256
WIRE2 0 183 10  0 0  0 0  H 256
WIRE2 0 201 7  0 0  0 0  H 256
WIRE2 0 219 12  0 0  0 0  H 256
WIRE2 0 237 13  0 0  0 0  H 256
```
</details>

---

### Sample 36: horizontal_eval_00014

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/horizontal_line/horizontal_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/horizontal_eval_00014_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.2968 |
| DICE | 0.4577 |
| BOUNDARY_F1 | 0.4907 |
| SKELETON_F1 | 0.1975 |
| ASSD | 2.5989 |
| HD95 | 6.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 19 12  0 0  0 0  H 256
WIRE2 0 38 9  0 0  0 0  H 256
WIRE2 0 57 7  0 0  0 0  H 256
WIRE2 0 76 10  0 0  0 0  H 256
WIRE2 0 95 12  0 0  0 0  H 256
WIRE2 0 114 10  0 0  0 0  H 256
WIRE2 0 133 7  0 0  0 0  H 256
WIRE2 0 152 10  0 0  0 0  H 256
WIRE2 0 171 7  0 0  0 0  H 256
WIRE2 0 190 8  0 0  0 0  H 256
WIRE2 0 209 7  0 0  0 0  H 256
WIRE2 0 228 12  0 0  0 0  H 256
```
</details>

---

### Sample 37: manhattan_eval_00000

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00000.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00000_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6070 |
| DICE | 0.7555 |
| BOUNDARY_F1 | 0.6794 |
| SKELETON_F1 | 0.5665 |
| ASSD | 2.8342 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 9  0 0  40 13  H -104
WIRE2 255 24 12  0 0  46 16  H -139 V 12 H -115
WIRE2 255 192 9  0 0  49 12  H -70 V 12 V 12 H -17
WIRE2 255 96 9  0 0  48 12  H -48
WIRE2 0 108 7  0 0  44 11  H 222 V -12
WIRE2 0 228 11  0 0  44 16  H 200 V -12
WIRE2 255 48 12  0 0  46 17  H -29 V 12
WIRE2 255 156 13  0 0  47 16  H -223 V -12
WIRE2 0 216 11  0 0  44 15  H 72 V -12
WIRE2 255 120 11  0 0  48 17  H -19 V -12
WIRE2 255 168 7  0 0  43 10  H -170
WIRE2 0 144 13  0 0  43 16  H 128 V -12
WIRE2 255 72 11  0 0  47 15  H -16 V -12
WIRE2 255 132 13  0 0  44 18  H -13 V -12
WIRE2 0 60 8  0 0  48 11  H 157 V 12
WIRE2 0 12 12  0 0  47 15  H 60 V -12
WIRE2 255 84 11  0 0  49 16  H -48 V 12
WIRE2 255 36 12  0 0  45 16  H -25 V 12
WIRE2 0 180 9  0 0  47 13  H 32 V -12 H 14
WIRE2 255 12 7  0 0  47 13  H -62 V 12
WIRE2 0 204 8  0 0  47 10  H 47
WIRE2 255 88 8  0 0  46 14  H -18
```
</details>

---

### Sample 38: manhattan_eval_00001

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00001.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00001_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5287 |
| DICE | 0.6917 |
| BOUNDARY_F1 | 0.5361 |
| SKELETON_F1 | 0.4724 |
| ASSD | 2.9488 |
| HD95 | 9.8489 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 236 9  0 0  48 11  H 93 V -16
WIRE2 0 28 9  0 0  0 0  H 255
WIRE2 255 12 13  0 0  0 0  H -255
WIRE2 0 220 10  0 0  47 16  H 65 V 16
WIRE2 255 108 8  0 0  45 11  H -205 V -16
WIRE2 255 124 12  0 0  47 17  H -85 V 16
WIRE2 255 60 12  0 0  48 17  H -188 V 16
WIRE2 255 44 11  0 0  49 15  H -114 V 16 V 16 V 16 V 16 H -81
WIRE2 0 156 8  0 0  43 13  H 89
WIRE2 255 188 10  0 0  45 16  H -128 V -16
WIRE2 255 76 11  0 0  0 0  H -255
WIRE2 0 172 12  0 0  46 18  H 109 V -16
WIRE2 0 140 13  0 0  44 16  H 251
WIRE2 0 92 11  0 0  45 13  H 67
WIRE2 255 180 9  0 0  0 0  H -255
WIRE2 255 204 9  0 0  44 14  H -109 V -16
WIRE2 255 52 13  0 0  43 16  H -173 V 16
WIRE2 255 228 7  0 0  47 10  H -85 V 16
```
</details>

---

### Sample 39: manhattan_eval_00002

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00002.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00002_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4544 |
| DICE | 0.6249 |
| BOUNDARY_F1 | 0.4948 |
| SKELETON_F1 | 0.3505 |
| ASSD | 4.4989 |
| HD95 | 18.3576 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 10  0 0  46 12  H 42 V 12 V 12 V 12 H 127
WIRE2 255 132 11  0 0  45 13  H -113 V -12
WIRE2 255 72 13  0 0  45 18  H -133 V 12
WIRE2 255 192 8  0 0  45 13  H -161 V 12
WIRE2 255 144 10  0 0  43 14  H -82
WIRE2 0 24 10  0 0  44 15  H 73
WIRE2 0 168 10  0 0  44 13  H 161 V -12
WIRE2 0 60 7  0 0  48 10  H 171
WIRE2 0 204 11  0 0  47 16  H 176 V 12
WIRE2 0 228 13  0 0  0 0  H 255
WIRE2 0 156 7  0 0  49 11  H 127 V -12
WIRE2 255 180 11  0 0  46 13  H -69 V -12
WIRE2 255 108 13  0 0  47 18  H -101 V -12
WIRE2 0 216 10  0 0  47 14  H 111
WIRE2 255 96 13  0 0  45 17  H -50
WIRE2 0 36 7  0 0  46 11  H 29 V 12 V 12 H 127
WIRE2 255 48 13  0 0  46 17  H -28 V 12
WIRE2 0 120 8  0 0  45 14  H 53 V -12 H 175
WIRE2 255 84 11  0 0  49 15  H -25 V 12 V 12 V 12 V 12 H -15
WIRE2 0 18 10  0 0  45 14  H 25 V 12
```
</details>

---

### Sample 40: manhattan_eval_00003

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00003.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00003_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5629 |
| DICE | 0.7203 |
| BOUNDARY_F1 | 0.4441 |
| SKELETON_F1 | 0.1995 |
| ASSD | 3.9431 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 12  0 0  44 14  H -115 V -12
WIRE2 255 120 10  0 0  47 13  H -119 V 12
WIRE2 0 108 10  0 0  46 13  H 28 V 12
WIRE2 255 72 10  0 0  44 15  H -188 V 12
WIRE2 255 216 13  0 0  45 17  H -192 V -12
WIRE2 0 24 13  0 0  45 18  H 25 V -12
WIRE2 255 36 10  0 0  49 14  H -191 V 12
WIRE2 0 12 12  0 0  0 0  H 255
WIRE2 255 204 10  0 0  49 15  H -148 V 12 H -45
WIRE2 255 192 10  0 0  44 16  H -124
WIRE2 0 96 8  0 0  47 11  H 28 V 12
WIRE2 0 168 9  0 0  47 14  H 175 V -12 H 55
WIRE2 255 60 10  0 0  45 15  H -51
WIRE2 0 48 12  0 0  48 17  H 32 V -12 V -12 H 173
WIRE2 0 156 13  0 0  0 0  H 255
WIRE2 0 228 12  0 0  46 14  H 55 V -12
WIRE2 0 132 13  0 0  44 15  H 25 V 12 V 12 V 12 V 12
```
</details>

---

### Sample 41: manhattan_eval_00004

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00004.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00004_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4974 |
| DICE | 0.6644 |
| BOUNDARY_F1 | 0.4671 |
| SKELETON_F1 | 0.3682 |
| ASSD | 3.1087 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 12  0 0  45 15  H -178 V -16 V -16 H -74
WIRE2 255 124 7  0 0  43 10  H -198 V 16 H -21
WIRE2 255 156 8  0 0  43 11  H -42 V 16
WIRE2 255 140 9  0 0  48 14  H -169
WIRE2 255 204 10  0 0  47 15  H -177 V -16 V -16 H -46
WIRE2 255 172 10  0 0  47 15  H -114
WIRE2 255 92 7  0 0  43 13  H -187 V 16
WIRE2 255 28 9  0 0  42 13  H -229
WIRE2 0 12 10  0 0  44 15  H 123 V 16
WIRE2 255 220 11  0 0  45 15  H -25 V 16 V 16 H -193
WIRE2 255 60 9  0 0  45 15  H -162 V -16
WIRE2 255 236 12  0 0  44 16  H -46 V -16
WIRE2 0 44 11  0 0  47 15  H 232
WIRE2 255 108 9  0 0  47 12  H -41
WIRE2 255 76 9  0 0  45 14  H -45 V -16
WIRE2 0 216 11  0 0  48 16  H 212 V 16
WIRE2 0 68 12  0 0  49 16  H 173 V -16
WIRE2 255 196 10  0 0  46 14  H -98
```
</details>

---

### Sample 42: manhattan_eval_00005

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00005.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00005_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4729 |
| DICE | 0.6421 |
| BOUNDARY_F1 | 0.5767 |
| SKELETON_F1 | 0.5560 |
| ASSD | 4.0345 |
| HD95 | 21.0238 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 13  0 0  0 0  H -79 V -15 H -176
WIRE2 0 147 9  0 0  45 14  H 85 V 15 V 15 H 110
WIRE2 255 177 10  0 0  46 13  H -105 V -15 H -44
WIRE2 255 27 12  0 0  45 15  H -146 V -15
WIRE2 255 192 10  0 0  46 15  H -92 V -15 V -15 H -10
WIRE2 0 117 13  0 0  46 17  H 26 V -15 V -15 V -15 V -15
WIRE2 0 132 10  0 0  45 15  H 26 V -15 V -15 V -15 V -15
WIRE2 255 162 9  0 0  47 13  H -37 V 15 H -48
WIRE2 255 207 7  0 0  44 13  H -56
WIRE2 0 87 10  0 0  46 13  H 58
WIRE2 255 12 11  0 0  46 15  H -102
WIRE2 255 72 10  0 0  45 13  H -107 V 15 H -67
WIRE2 255 102 10  0 0  49 15  H -25 V -15 V -15 V -15 V -15
WIRE2 0 12 11  0 0  46 16  H 73 V 15
WIRE2 0 57 7  0 0  48 11  H 15 V -15 V -15 V -15 H 17
WIRE2 255 237 13  0 0  0 0  H -255
```
</details>

---

### Sample 43: manhattan_eval_00006

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00006.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00006_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4309 |
| DICE | 0.6023 |
| BOUNDARY_F1 | 0.4772 |
| SKELETON_F1 | 0.2550 |
| ASSD | 3.4723 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 12  0 0  48 14  H 78
WIRE2 255 132 10  0 0  44 14  H -172 V -12
WIRE2 255 108 10  0 0  48 15  H -127
WIRE2 255 204 11  0 0  0 0  H -255
WIRE2 0 156 8  0 0  48 11  H 29 V 12 V 12 V 12 V 12
WIRE2 255 168 11  0 0  44 14  H -163 V -12
WIRE2 255 192 11  0 0  47 15  H -36 V 12
WIRE2 255 216 11  0 0  43 15  H -27
WIRE2 0 228 11  0 0  44 14  H 41
WIRE2 255 48 7  0 0  46 12  H -148 V 12 V 12 V 12 V 12 H -54
WIRE2 0 144 7  0 0  44 10  H 67 V -12
WIRE2 0 240 7  0 0  47 13  H 135 V -12 H 36
WIRE2 0 72 12  0 0  43 18  H 44
WIRE2 255 96 11  0 0  49 14  H -114
WIRE2 255 24 8  0 0  49 11  H -218 V 12
WIRE2 255 60 10  0 0  43 14  H -75 V 12
WIRE2 255 180 12  0 0  45 17  H -37 V 12
WIRE2 255 84 12  0 0  43 16  H -106
```
</details>

---

### Sample 44: manhattan_eval_00007

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00007.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00007_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3461 |
| DICE | 0.5142 |
| BOUNDARY_F1 | 0.5578 |
| SKELETON_F1 | 0.3118 |
| ASSD | 3.2640 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 0  40 11  H -80 V 21 V 21 H -131
WIRE2 255 117 11  0 0  44 16  H -186
WIRE2 255 180 7  0 0  45 11  H -184 V 21
WIRE2 255 159 13  0 0  49 17  H -135 V -21 H -21
WIRE2 0 201 13  0 0  43 17  H 251
WIRE2 255 33 11  0 0  47 14  H -39
WIRE2 255 138 11  0 0  43 14  H -62
WIRE2 255 243 11  0 0  0 0  H -255
WIRE2 0 54 11  0 0  48 14  H 140
WIRE2 0 222 13  0 0  0 0  H 255
WIRE2 255 96 13  0 0  47 18  H -59 V -21
WIRE2 0 75 13  0 0  46 17  H 131 V -21 V -21 H 42
WIRE2 0 102 12  0 0  47 17  H 127 V -21 V -21 V -21 H 17
WIRE2 0 162 12  0 0  48 18  H 25 V 21 H 45
```
</details>

---

### Sample 45: manhattan_eval_00008

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00008.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00008_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3791 |
| DICE | 0.5497 |
| BOUNDARY_F1 | 0.4118 |
| SKELETON_F1 | 0.2547 |
| ASSD | 3.8535 |
| HD95 | 14.3178 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 8  0 0  45 12  H 97 V -16 V -16 V -16 V -16
WIRE2 255 140 9  0 0  0 0  H -255
WIRE2 255 44 11  0 0  47 13  H -173 V 16
WIRE2 255 12 11  0 0  43 15  H -151 V 16
WIRE2 0 188 8  0 0  49 13  H 44 V 16
WIRE2 0 124 9  0 0  43 13  H 88 V -16
WIRE2 255 28 11  0 0  43 15  H -55 V -16
WIRE2 0 76 9  0 0  44 13  H 41 V -16
WIRE2 255 108 10  0 0  45 15  H -88
WIRE2 255 220 9  0 0  44 11  H -227 V 16
WIRE2 0 60 8  0 0  0 0  H 255
WIRE2 0 92 12  0 0  46 18  H 70 V -16
WIRE2 255 172 9  0 0  44 11  H -223
WIRE2 255 156 8  0 0  46 10  H -155
WIRE2 255 132 12  0 0  48 18  H -128
WIRE2 0 236 13  0 0  47 16  H 17 V 16
WIRE2 0 216 9  0 0  48 14  H 16 V 16
```
</details>

---

### Sample 46: manhattan_eval_00009

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00009.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00009_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6124 |
| DICE | 0.7596 |
| BOUNDARY_F1 | 0.7266 |
| SKELETON_F1 | 0.7018 |
| ASSD | 2.8655 |
| HD95 | 19.0263 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 13  0 0  45 18  H -150
WIRE2 0 180 10  0 0  44 15  H 68 V 21
WIRE2 255 138 7  0 0  44 10  H -163
WIRE2 0 12 11  0 0  0 0  H 255
WIRE2 0 54 12  0 0  43 17  H 184
WIRE2 0 159 8  0 0  43 13  H 84
WIRE2 255 201 10  0 0  46 16  H -48 V -21
WIRE2 255 33 12  0 0  43 17  H -159
WIRE2 255 75 10  0 0  49 14  H -47 V 21
WIRE2 0 117 8  0 0  47 10  H 69 V -21
WIRE2 255 96 8  0 0  46 13  H -25 V 21
WIRE2 255 243 11  0 0  47 14  H -144
WIRE2 255 27 12  0 0  45 17  H -25 V 21 H -127
```
</details>

---

### Sample 47: manhattan_eval_00010

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00010.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00010_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4236 |
| DICE | 0.5951 |
| BOUNDARY_F1 | 0.3488 |
| SKELETON_F1 | 0.2001 |
| ASSD | 4.6732 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 144 12  0 0  47 15  H -26 V -12 V -12 V -12 H -37
WIRE2 0 168 9  0 0  47 11  H 44
WIRE2 255 240 13  0 0  46 17  H -88 V -12
WIRE2 0 204 12  0 0  0 0  H 255
WIRE2 255 120 12  0 0  47 16  H -30 V 12 V 12 V 12 H -67
WIRE2 0 72 11  0 0  46 17  H 68 V 12 H 139
WIRE2 255 216 7  0 0  48 13  H -43 V 12
WIRE2 255 60 13  0 0  45 16  H -230 V -12
WIRE2 0 108 7  0 0  46 12  H 114 V -12
WIRE2 255 36 9  0 0  47 13  H -22 V -12
WIRE2 0 12 13  0 0  45 17  H 35 V 12
WIRE2 255 156 12  0 0  45 15  H -27 V -12
WIRE2 0 96 7  0 0  45 12  H 37 V 12
WIRE2 255 180 10  0 0  45 15  H -75 V -12
WIRE2 255 48 11  0 0  47 16  H -16 V -12
WIRE2 0 24 12  0 0  43 16  H 14 V 12
WIRE2 0 192 10  0 0  44 15  H 106 V -12
WIRE2 255 228 10  0 0  48 15  H -39 V 12
WIRE2 255 132 13  0 0  45 16  H -25 V 12 V 12 V 12 H -18
WIRE2 255 84 11  0 0  46 14  H -25 V 12 V 12 V 12 H -11
```
</details>

---

### Sample 48: manhattan_eval_00011

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00011.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00011_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5415 |
| DICE | 0.7026 |
| BOUNDARY_F1 | 0.5442 |
| SKELETON_F1 | 0.4652 |
| ASSD | 3.0054 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 9  0 0  0 0  H 195 V 15 H 60
WIRE2 0 222 8  0 0  0 0  H 255
WIRE2 0 177 10  0 0  48 14  H 168
WIRE2 0 129 11  0 0  44 14  H 215
WIRE2 0 27 7  0 0  43 12  H 57
WIRE2 0 138 11  0 0  0 0  H 255
WIRE2 0 237 11  0 0  0 0  H 255
WIRE2 0 162 8  0 0  0 0  H 255
WIRE2 0 192 11  0 0  49 17  H 145
WIRE2 0 147 8  0 0  43 12  H 76 V -15 V -15 V -15 V -15 H 95
WIRE2 0 207 8  0 0  43 14  H 219 V -15
WIRE2 0 42 11  0 0  48 17  H 118 V -15
WIRE2 0 72 11  0 0  49 17  H 231
WIRE2 0 57 8  0 0  43 11  H 68 V -15
WIRE2 0 102 7  0 0  49 13  H 157
WIRE2 255 87 11  0 0  49 17  H -105
WIRE2 255 12 9  0 0  43 12  H -38 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 49: manhattan_eval_00012

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00012.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00012_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4484 |
| DICE | 0.6191 |
| BOUNDARY_F1 | 0.5146 |
| SKELETON_F1 | 0.4295 |
| ASSD | 2.7898 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 207 11  0 0  0 0  H 255
WIRE2 255 102 10  0 0  0 0  H -255
WIRE2 0 12 9  0 0  49 13  H 218
WIRE2 0 63 8  0 0  48 11  H 102
WIRE2 255 240 11  0 0  0 0  H -255
WIRE2 0 222 11  0 0  49 14  H 164
WIRE2 255 180 8  0 0  0 0  H -255
WIRE2 0 90 9  0 0  0 0  H 255
WIRE2 255 27 12  0 0  0 0  H -255
WIRE2 0 138 7  0 0  0 0  H 255
WIRE2 0 117 9  0 0  0 0  H 255
WIRE2 255 159 9  0 0  43 12  H -90 V 21
WIRE2 255 126 8  0 0  49 12  H -162
WIRE2 255 192 11  0 0  44 14  H -43
WIRE2 0 51 9  0 0  48 12  H 60
```
</details>

---

### Sample 50: manhattan_eval_00013

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00013.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00013_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3897 |
| DICE | 0.5609 |
| BOUNDARY_F1 | 0.4861 |
| SKELETON_F1 | 0.3055 |
| ASSD | 3.2131 |
| HD95 | 14.0532 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 201 9  0 0  49 12  H -147 V -21 V -21 H -64
WIRE2 255 12 12  0 0  44 17  H -117 V 21
WIRE2 255 243 10  0 0  44 13  H -49
WIRE2 255 117 7  0 0  48 10  H -245
WIRE2 0 222 12  0 0  45 17  H 70 V 21
WIRE2 0 159 8  0 0  48 11  H 68 V 21
WIRE2 0 33 11  0 0  46 13  H 186
WIRE2 255 180 8  0 0  46 12  H -168
WIRE2 0 138 8  0 0  49 12  H 43
WIRE2 255 54 10  0 0  49 16  H -138
WIRE2 0 96 9  0 0  44 11  H 156 V -21 V -21 V -21 H 71
WIRE2 0 75 10  0 0  49 15  H 56 V -21
WIRE2 255 102 10  0 0  44 13  H -204
WIRE2 0 120 8  0 0  43 12  H 15
WIRE2 255 27 7  0 0  49 11  H -71
```
</details>

---

### Sample 51: manhattan_eval_00014

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00014.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00014_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5176 |
| DICE | 0.6821 |
| BOUNDARY_F1 | 0.6368 |
| SKELETON_F1 | 0.5957 |
| ASSD | 2.5872 |
| HD95 | 11.1803 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 80 13  0 0  0 0  H -150 V -17 V -17 V -17 V -17
WIRE2 0 148 9  0 0  49 13  H 92 V -17
WIRE2 255 131 9  0 0  45 14  H -120 V 17
WIRE2 255 12 9  0 0  47 14  H -101 V 17
WIRE2 255 165 11  0 0  45 14  H -108 V 17
WIRE2 255 63 10  0 0  46 15  H -212 V 17
WIRE2 255 233 10  0 0  46 15  H -138 V -17
WIRE2 255 29 12  0 0  47 17  H -31 V -17
WIRE2 255 97 10  0 0  49 16  H -129 V 17
WIRE2 255 46 11  0 0  0 0  H -255
WIRE2 0 182 11  0 0  45 14  H 146 V -17
WIRE2 0 216 8  0 0  46 13  H 86 V 17
WIRE2 255 199 9  0 0  47 11  H -27 V 17
WIRE2 0 114 9  0 0  44 13  H 71
WIRE2 255 126 8  0 0  49 11  H -103 V 17
```
</details>

---

### Sample 52: manhattan_eval_00015

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00015.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00015_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5217 |
| DICE | 0.6857 |
| BOUNDARY_F1 | 0.5332 |
| SKELETON_F1 | 0.4539 |
| ASSD | 4.1501 |
| HD95 | 30.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 164 9  0 0  47 12  H 191
WIRE2 0 12 10  0 0  0 0  H 255
WIRE2 0 188 7  0 0  48 13  H 62 V -16
WIRE2 0 172 8  0 0  44 14  H 102 V 16
WIRE2 0 220 10  0 0  45 15  H 163
WIRE2 0 236 10  0 0  43 15  H 102 V -16 V -16 V -16 V -16
WIRE2 0 92 11  0 0  46 13  H 115 V -16
WIRE2 0 124 13  0 0  0 0  H 255
WIRE2 0 28 11  0 0  43 14  H 55 V 16 V 16 V 16 H 144
WIRE2 0 60 10  0 0  48 14  H 212 V -16 H 35
WIRE2 0 108 10  0 0  0 0  H 255
WIRE2 0 204 7  0 0  44 11  H 62 V -16
WIRE2 0 140 8  0 0  42 10  H 45 V 16
WIRE2 0 76 10  0 0  49 13  H 212 V -16 H 22
WIRE2 0 44 12  0 0  45 16  H 229 V -16 H 16
WIRE2 0 196 7  0 0  49 10  H 25 V -16
```
</details>

---

### Sample 53: manhattan_eval_00016

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00016.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00016_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7338 |
| DICE | 0.8464 |
| BOUNDARY_F1 | 0.7632 |
| SKELETON_F1 | 0.6208 |
| ASSD | 2.1256 |
| HD95 | 11.0994 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 96 10  0 0  0 0  H 255
WIRE2 0 180 10  0 0  47 13  H 37 V -12
WIRE2 255 120 9  0 0  46 15  H -75 V 12 H -74
WIRE2 0 156 8  0 0  45 11  H 221 V 12
WIRE2 255 24 10  0 0  42 14  H -215
WIRE2 0 240 13  0 0  0 0  H 255
WIRE2 0 216 12  0 0  49 15  H 233 V 12
WIRE2 255 84 12  0 0  45 18  H -174
WIRE2 0 228 12  0 0  49 18  H 231
WIRE2 0 108 10  0 0  0 0  H 255
WIRE2 0 12 13  0 0  49 19  H 158 V 12 V 12 V 12 H 86
WIRE2 255 168 12  0 0  0 0  H -255
WIRE2 255 48 8  0 0  49 13  H -103 V -12
WIRE2 0 36 13  0 0  40 18  H 129
WIRE2 255 72 7  0 0  0 0  H -255
WIRE2 255 192 10  0 0  49 13  H -27 V -12
WIRE2 0 60 12  0 0  49 18  H 95 V -12 V -12 H 159
WIRE2 255 144 7  0 0  48 10  H -198 V 12
WIRE2 255 204 8  0 0  43 14  H -19
WIRE2 255 132 7  0 0  46 10  H -42
WIRE2 255 114 7  0 0  48 10  H -54
```
</details>

---

### Sample 54: manhattan_eval_00017

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00017.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00017_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4267 |
| DICE | 0.5981 |
| BOUNDARY_F1 | 0.4753 |
| SKELETON_F1 | 0.3371 |
| ASSD | 3.8593 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 192 7  0 0  46 10  H -62 V 15
WIRE2 0 27 11  0 0  48 13  H 192 V 15
WIRE2 0 12 12  0 0  44 16  H 239 V 15
WIRE2 0 42 12  0 0  49 16  H 238 V -15 H 15
WIRE2 0 147 12  0 0  48 17  H 177
WIRE2 255 162 8  0 0  49 12  H -145 V 15 V 15 V 15 V 15
WIRE2 255 177 12  0 0  48 16  H -71
WIRE2 255 117 7  0 0  0 0  H -255
WIRE2 255 207 10  0 0  46 14  H -27 V -15 H -17
WIRE2 0 132 13  0 0  46 17  H 59 V 15 H 105
WIRE2 255 222 13  0 0  0 0  H -255
WIRE2 255 102 10  0 0  47 13  H -232
WIRE2 0 87 7  0 0  44 11  H 85
WIRE2 255 237 13  0 0  44 16  H -117
WIRE2 255 182 7  0 0  47 12  H -18
WIRE2 255 120 7  0 0  47 10  H -20 V 15 H -17
WIRE2 255 72 10  0 0  45 15  H -132
WIRE2 255 57 7  0 0  45 11  H -231
WIRE2 0 102 10  0 0  43 13  H 185 V 15 V 15 H 24
WIRE2 0 212 13  0 0  45 16  H 192
WIRE2 0 97 10  0 0  44 14  H 100
WIRE2 0 117 7  0 0  49 10  H 21
```
</details>

---

### Sample 55: manhattan_eval_00018

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00018.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00018_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4667 |
| DICE | 0.6364 |
| BOUNDARY_F1 | 0.5780 |
| SKELETON_F1 | 0.2692 |
| ASSD | 3.0574 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 9  0 0  0 0  H -255
WIRE2 255 144 8  0 0  46 11  H -114 V 12 V 12 V 12 V 12
WIRE2 0 228 8  0 0  45 11  H 54 V 12 H 24
WIRE2 255 120 7  0 0  0 0  H -255
WIRE2 0 12 7  0 0  45 12  H 135
WIRE2 255 72 10  0 0  47 15  H -129
WIRE2 255 24 12  0 0  47 17  H -118
WIRE2 255 108 13  0 0  0 0  H -255
WIRE2 255 48 7  0 0  45 13  H -187 V 12 V 12 V 12 V 12
WIRE2 255 168 7  0 0  49 13  H -199 V -12
WIRE2 255 180 7  0 0  49 10  H -189 V -12 V -12 V -12 V -12
WIRE2 255 192 12  0 0  0 0  H -255
WIRE2 255 36 7  0 0  48 10  H -152
WIRE2 255 84 11  0 0  46 14  H -29 V 12
WIRE2 255 156 7  0 0  45 10  H -126 V 12
WIRE2 255 216 10  0 0  47 14  H -40 V 12 H -104
WIRE2 255 96 11  0 0  43 17  H -25 V -12
WIRE2 255 132 12  0 0  46 15  H -81
```
</details>

---

### Sample 56: manhattan_eval_00019

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00019.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00019_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5135 |
| DICE | 0.6786 |
| BOUNDARY_F1 | 0.6043 |
| SKELETON_F1 | 0.4287 |
| ASSD | 2.6497 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 148 8  0 0  0 0  H 255
WIRE2 0 107 9  0 0  44 12  H 124 V 17
WIRE2 0 199 8  0 0  47 13  H 50 V -17
WIRE2 0 51 12  0 0  0 0  H 255
WIRE2 0 12 8  0 0  0 0  H 255
WIRE2 255 182 11  0 0  47 17  H -30 V -17
WIRE2 0 80 7  0 0  48 10  H 51
WIRE2 255 29 12  0 0  45 16  H -67 V 17
WIRE2 255 233 10  0 0  48 14  H -30 V -17
WIRE2 255 165 7  0 0  45 10  H -19 V -17
WIRE2 0 216 7  0 0  43 10  H 180 V 17
WIRE2 255 46 8  0 0  48 11  H -46
WIRE2 0 94 9  0 0  45 14  H 124 V 17 V 17 V 17 V 17
WIRE2 255 131 12  0 0  0 0  H -255
WIRE2 255 68 11  0 0  47 15  H -148 V -17 V -17 V -17
WIRE2 255 114 8  0 0  48 12  H -25 V 17
WIRE2 255 192 11  0 0  46 14  H -83 V 17
```
</details>

---

### Sample 57: manhattan_eval_00020

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00020.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00020_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4951 |
| DICE | 0.6623 |
| BOUNDARY_F1 | 0.6081 |
| SKELETON_F1 | 0.6089 |
| ASSD | 3.1481 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 10  47 11  H -103 V 21
WIRE2 255 243 11  0 13  46 16  H -81
WIRE2 0 222 11  0 15  46 14  H 134 V -21 V -21 H 56
WIRE2 0 180 10  0 11  46 12  H 79 V 21
WIRE2 0 117 7  0 12  49 11  H 151 V -21
WIRE2 255 201 10  0 13  49 15  H -100 V -21 V -21 H -139
WIRE2 255 138 13  0 13  45 17  H -68 V 21 H -154
WIRE2 0 159 12  0 11  47 16  H 140 V -21 V -21 V -21 V -21 V -21
WIRE2 255 54 8  0 11  47 13  H -216 V 21 H -27
WIRE2 255 96 12  0 13  46 17  H -175 V -21
WIRE2 0 75 10  0 13  49 14  H 31 V -21 V -21 V -21
WIRE2 0 132 9  0 11  45 12  H 58 V -21
WIRE2 255 33 7  0 12  0 12  H -213 V 21 H -30
```
</details>

---

### Sample 58: manhattan_eval_00021

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00021.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00021_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4422 |
| DICE | 0.6132 |
| BOUNDARY_F1 | 0.6925 |
| SKELETON_F1 | 0.4773 |
| ASSD | 2.5778 |
| HD95 | 12.3693 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 221 11  0 0  48 13  H 63
WIRE2 255 183 9  0 0  0 0  H -255
WIRE2 0 29 11  0 0  48 14  H 120
WIRE2 255 12 8  0 0  0 0  H -255
WIRE2 255 199 7  0 0  0 0  H -255
WIRE2 255 164 10  0 0  44 14  H -184
WIRE2 255 148 11  0 0  43 14  H -42
WIRE2 0 126 7  0 0  43 10  H 117 V 17 H 59
WIRE2 255 114 9  0 0  48 14  H -189 V 17 V 17 V 17 H -66
WIRE2 0 97 8  0 0  44 12  H 189 V -17 V -17 H 15
WIRE2 255 238 12  0 0  45 17  H -54
WIRE2 0 63 10  0 0  43 15  H 179 V -17
WIRE2 255 46 13  0 0  43 15  H -28 V 17
WIRE2 0 80 8  0 0  47 10  H 165
```
</details>

---

### Sample 59: manhattan_eval_00022

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00022.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00022_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5369 |
| DICE | 0.6986 |
| BOUNDARY_F1 | 0.6587 |
| SKELETON_F1 | 0.6497 |
| ASSD | 3.1519 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 126 7  0 0  46 10  H -102 V 21
WIRE2 0 12 11  0 0  45 15  H 208 V 21 V 21 H 46
WIRE2 0 243 10  0 0  45 14  H 205 V -21
WIRE2 255 180 12  0 0  45 16  H -221 V -21
WIRE2 0 54 9  0 0  43 12  H 228
WIRE2 0 159 11  0 0  47 17  H 30 V -21
WIRE2 255 117 7  0 0  49 13  H -150
WIRE2 255 138 8  0 0  45 10  H -25 V 21 V 21 V 21 V 21
WIRE2 255 75 9  0 0  45 15  H -93 V -21 V -21 V -21 H -146
WIRE2 0 96 10  0 0  46 15  H 41
WIRE2 255 201 8  0 0  49 11  H -25 V -21
WIRE2 0 222 13  0 0  48 17  H 73 V -21
WIRE2 0 33 12  0 0  48 17  H 92
WIRE2 255 162 9  0 0  48 12  H -44 V -21 H -11
```
</details>

---

### Sample 60: manhattan_eval_00023

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00023.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00023_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4741 |
| DICE | 0.6432 |
| BOUNDARY_F1 | 0.5696 |
| SKELETON_F1 | 0.4666 |
| ASSD | 3.5079 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 228 7  0 0  47 10  H 64 V -12
WIRE2 255 24 9  0 0  47 14  H -17 V -12
WIRE2 0 72 13  0 0  44 18  H 51
WIRE2 255 48 11  0 0  47 16  H -64 V 12
WIRE2 255 84 12  0 0  44 18  H -253
WIRE2 255 168 10  0 0  0 0  H -255
WIRE2 255 108 8  0 0  45 12  H -25 V 12 H -224
WIRE2 255 132 9  0 0  44 11  H -86
WIRE2 255 240 7  0 0  46 11  H -43 V -12
WIRE2 0 204 8  0 0  46 13  H 33 V 12
WIRE2 255 12 11  0 0  45 16  H -14
WIRE2 0 180 8  0 0  44 12  H 203 V 12
WIRE2 0 156 7  0 0  46 10  H 230
WIRE2 0 216 11  0 0  43 15  H 11
WIRE2 255 120 7  0 0  47 10  H -27
WIRE2 255 144 8  0 0  47 13  H -77
WIRE2 0 60 12  0 0  46 15  H 68
WIRE2 0 36 9  0 0  48 13  H 234 V -12
WIRE2 255 96 10  0 0  45 15  H -23 V 12 V 12 H -17
WIRE2 255 192 7  0 0  47 12  H -157
```
</details>

---

### Sample 61: manhattan_eval_00024

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00024.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00024_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4288 |
| DICE | 0.6002 |
| BOUNDARY_F1 | 0.5743 |
| SKELETON_F1 | 0.3480 |
| ASSD | 3.4145 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 144 11  0 0  0 0  H -255
WIRE2 255 228 7  0 0  46 11  H -40
WIRE2 0 84 10  0 0  43 15  H 136 V -12
WIRE2 255 216 7  0 0  43 11  H -163 V 12 H -86
WIRE2 0 12 13  0 0  46 15  H 134 V 12
WIRE2 255 180 13  0 0  48 15  H -45
WIRE2 0 36 8  0 0  45 14  H 27 V 12
WIRE2 0 132 9  0 0  49 12  H 25 V 12
WIRE2 0 192 9  0 0  47 13  H 242
WIRE2 0 120 10  0 0  43 15  H 28 V -12 V -12 V -12 V -12
WIRE2 0 156 11  0 0  49 17  H 158 V 12 H 93
WIRE2 255 108 7  0 0  49 13  H -187 V 12
WIRE2 255 96 12  0 0  0 0  H -255
WIRE2 255 48 7  0 0  44 13  H -216
WIRE2 0 24 13  0 0  49 17  H 30 V 12
WIRE2 0 60 8  0 0  47 13  H 194 V 12
WIRE2 0 72 9  0 0  47 12  H 194 V 12 V 12 H 58
```
</details>

---

### Sample 62: manhattan_eval_00025

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00025.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00025_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4917 |
| DICE | 0.6592 |
| BOUNDARY_F1 | 0.5039 |
| SKELETON_F1 | 0.3708 |
| ASSD | 3.3254 |
| HD95 | 12.3693 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 194 9  0 0  0 0  H 255
WIRE2 255 222 8  0 0  40 13  H -113 V 13 H -139
WIRE2 255 233 8  0 0  43 13  H -105 V -13 V -13 V -13 V -13
WIRE2 0 207 8  0 0  46 13  H 124
WIRE2 255 181 12  0 0  46 17  H -159
WIRE2 0 168 8  0 0  44 12  H 235 V 13
WIRE2 255 142 8  0 0  45 11  H -51
WIRE2 255 25 12  0 0  49 15  H -100 V -13
WIRE2 255 155 7  0 0  45 10  H -55 V -13
WIRE2 255 12 7  0 0  48 10  H -45 V 13 V 13 V 13 V 13
WIRE2 0 51 8  0 0  43 12  H 103 V -13
WIRE2 255 116 8  0 0  43 14  H -206 V 13
WIRE2 255 90 10  0 0  45 15  H -165
WIRE2 0 38 10  0 0  43 14  H 103 V -13
WIRE2 255 129 7  0 0  44 10  H -235
WIRE2 255 103 10  0 0  0 0  H -255
WIRE2 255 77 13  0 0  49 18  H -63 V -13 V -13 H -86
WIRE2 255 64 12  0 0  44 16  H -36 V 13
WIRE2 255 210 8  0 0  48 13  H -56 V 13 H -27
```
</details>

---

### Sample 63: manhattan_eval_00026

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00026.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00026_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5454 |
| DICE | 0.7058 |
| BOUNDARY_F1 | 0.6924 |
| SKELETON_F1 | 0.6746 |
| ASSD | 2.3032 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 42 13  0 0  0 0  H 172 V -15 H 83
WIRE2 0 180 9  0 0  47 12  H 55 V 15
WIRE2 0 117 9  0 0  49 14  H 75
WIRE2 0 207 8  0 0  0 0  H 255
WIRE2 0 222 10  0 0  49 13  H 169 V -15
WIRE2 255 177 11  0 0  44 15  H -149 V -15
WIRE2 255 12 7  0 0  44 10  H -28 V 15
WIRE2 255 237 9  0 0  46 13  H -197 V -15
WIRE2 255 27 9  0 0  47 15  H -40
WIRE2 255 162 8  0 0  0 0  H -255
WIRE2 255 72 7  0 0  48 10  H -165 V -15
WIRE2 255 102 9  0 0  0 0  H -255
WIRE2 0 27 7  0 0  47 11  H 188 V -15
WIRE2 0 87 10  0 0  49 15  H 211 V -15
WIRE2 255 132 9  0 0  47 11  H -65
WIRE2 255 147 10  0 0  43 14  H -84 V -15
WIRE2 0 240 11  0 0  47 13  H 26 V -15
```
</details>

---

### Sample 64: manhattan_eval_00027

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00027.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00027_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6546 |
| DICE | 0.7913 |
| BOUNDARY_F1 | 0.6867 |
| SKELETON_F1 | 0.5857 |
| ASSD | 2.7887 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 168 7  0 0  46 10  H -83 V 12 H -168
WIRE2 0 180 7  0 0  46 10  H 127
WIRE2 0 192 11  0 0  46 16  H 252
WIRE2 0 144 9  0 0  48 12  H 28 V 12 V 12 V 12 V 12
WIRE2 0 60 12  0 0  47 16  H 78
WIRE2 255 204 7  0 0  45 10  H -193
WIRE2 0 120 7  0 0  45 10  H 28 V -12
WIRE2 0 72 7  0 0  48 13  H 25 V 12
WIRE2 0 24 11  0 0  49 17  H 28 V -12
WIRE2 0 48 12  0 0  49 18  H 18
WIRE2 255 216 7  0 0  48 12  H -77 V 12
WIRE2 255 12 9  0 0  48 14  H -26 V 12 V 12 V 12 V 12
WIRE2 255 108 12  0 0  43 15  H -240
WIRE2 0 36 7  0 0  44 10  H 64 V 12
WIRE2 255 228 7  0 0  43 13  H -55
WIRE2 255 84 7  0 0  47 10  H -193 V -12 V -12 V -12 V -12
WIRE2 255 132 13  0 0  45 16  H -25 V -12
WIRE2 255 156 8  0 0  43 12  H -73
WIRE2 0 132 7  0 0  47 10  H 15 V -12
WIRE2 255 96 12  0 0  45 15  H -224
WIRE2 0 188 10  0 0  48 14  H 125
WIRE2 255 24 12  0 0  48 17  H -132 V -12 H -40
WIRE2 0 108 11  0 0  44 16  H 25 V 12 V 12 V 12 V 12
```
</details>

---

### Sample 65: manhattan_eval_00028

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00028.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00028_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5201 |
| DICE | 0.6843 |
| BOUNDARY_F1 | 0.4599 |
| SKELETON_F1 | 0.3272 |
| ASSD | 3.8077 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 207 11  0 0  0 0  H 255
WIRE2 255 222 9  0 0  49 12  H -107 V -15 V -15 H -148
WIRE2 0 117 10  0 0  49 15  H 252
WIRE2 0 132 10  0 0  44 14  H 103 V 15 H 116
WIRE2 255 147 7  0 0  48 10  H -25 V -15
WIRE2 255 102 10  0 0  0 0  H -255
WIRE2 0 177 7  0 0  46 10  H 221 V -15
WIRE2 255 12 10  0 0  46 13  H -87 V 15
WIRE2 0 42 7  0 0  43 13  H 233 V 15
WIRE2 255 27 11  0 0  47 16  H -224
WIRE2 255 72 12  0 0  49 16  H -207 V -15
WIRE2 0 57 10  0 0  47 13  H 25 V -15 H 108
WIRE2 255 87 12  0 0  43 17  H -106 V 15
WIRE2 255 162 8  0 0  40 12  H -27 V -15
WIRE2 0 192 11  0 0  48 16  H 25 V 15 H 153
WIRE2 255 237 8  0 0  49 13  H -112 V -15
WIRE2 255 195 10  0 0  43 13  H -21
WIRE2 255 210 12  0 0  43 16  H -60
WIRE2 0 12 7  0 0  43 12  H 152
WIRE2 255 138 10  0 0  43 14  H -28 V 15 V 15 V 15 V 15 H -19
```
</details>

---

### Sample 66: manhattan_eval_00029

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00029.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00029_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6789 |
| DICE | 0.8087 |
| BOUNDARY_F1 | 0.7862 |
| SKELETON_F1 | 0.8148 |
| ASSD | 2.0792 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 31 12  0 0  0 0  H 223 V -19 H 32
WIRE2 0 240 11  0 0  49 14  H 98 V -19
WIRE2 255 202 10  0 0  49 16  H -58
WIRE2 255 69 7  0 0  0 0  H -255
WIRE2 0 126 9  0 0  44 14  H 42 V -19
WIRE2 255 164 8  0 0  45 12  H -211 V -19 V -19 V -19 V -19
WIRE2 0 12 9  0 0  43 12  H 86
WIRE2 255 145 7  0 0  45 11  H -69
WIRE2 0 50 7  0 0  43 13  H 248
WIRE2 0 88 7  0 0  46 10  H 25 V -19
WIRE2 255 221 8  0 0  45 12  H -163
WIRE2 255 107 11  0 0  43 13  H -75 V -19 V -19 H -135
WIRE2 255 183 9  0 0  48 12  H -153 V 19
```
</details>

---

### Sample 67: manhattan_eval_00030

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00030.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00030_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6993 |
| DICE | 0.8230 |
| BOUNDARY_F1 | 0.8042 |
| SKELETON_F1 | 0.8034 |
| ASSD | 1.8735 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 11  0 0  48 15  H 182 V 16 V 16 H 64
WIRE2 255 220 7  0 0  48 11  H -59
WIRE2 255 12 10  0 0  45 15  H -60 V 16
WIRE2 0 108 10  0 0  46 15  H 31 V -16
WIRE2 0 124 8  0 0  0 0  H 62 V -16 H 193
WIRE2 0 60 10  0 0  48 14  H 189 V -16
WIRE2 0 28 9  0 0  43 11  H 40 V -16
WIRE2 255 172 13  0 0  45 16  H -62 V -16
WIRE2 255 44 8  0 0  44 12  H -47
WIRE2 0 92 7  0 0  0 0  H 255
WIRE2 255 236 11  0 0  45 15  H -76 V -16 V -16 V -16 H -160
WIRE2 0 140 7  0 0  43 11  H 111 V 16 H 66
WIRE2 255 188 7  0 0  46 13  H -227 V 16 H -28
WIRE2 255 76 13  0 0  0 0  H -255
WIRE2 255 156 7  0 0  48 10  H -56
```
</details>

---

### Sample 68: manhattan_eval_00031

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00031.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00031_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4845 |
| DICE | 0.6527 |
| BOUNDARY_F1 | 0.5330 |
| SKELETON_F1 | 0.3291 |
| ASSD | 2.9449 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 188 13  0 0  0 0  H 148 V -16 V -16 H 107
WIRE2 255 140 10  0 0  0 0  H -255
WIRE2 255 156 7  0 0  48 10  H -25
WIRE2 0 28 9  0 0  0 0  H 255
WIRE2 255 172 11  0 0  49 13  H -43 V -16
WIRE2 255 124 12  0 0  0 0  H -255
WIRE2 255 236 13  0 0  48 18  H -197
WIRE2 255 60 10  0 0  0 0  H -255
WIRE2 255 220 9  0 0  49 13  H -180
WIRE2 0 92 11  0 0  0 0  H 255
WIRE2 0 108 7  0 0  45 10  H 109 V 16
WIRE2 0 12 12  0 0  47 16  H 92
WIRE2 0 76 7  0 0  0 0  H 255
WIRE2 255 12 9  0 0  0 0  H -255
WIRE2 255 44 7  0 0  0 0  H -255
WIRE2 255 204 7  0 0  0 0  H -255
WIRE2 255 116 10  0 0  49 14  H -133
```
</details>

---

### Sample 69: manhattan_eval_00032

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00032.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00032_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4096 |
| DICE | 0.5811 |
| BOUNDARY_F1 | 0.5427 |
| SKELETON_F1 | 0.3625 |
| ASSD | 3.3331 |
| HD95 | 16.0809 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 216 10  0 0  0 0  H -255
WIRE2 255 165 7  0 0  0 0  H -255
WIRE2 0 240 8  0 0  45 10  H 77 V -21
WIRE2 255 27 8  0 0  0 0  H -210 V 21 H -45
WIRE2 255 138 9  0 0  48 15  H -180 V 21
WIRE2 255 117 9  0 0  49 13  H -112 V -21
WIRE2 255 12 7  0 0  45 10  H -227 V 21
WIRE2 0 201 9  0 0  45 14  H 33 V -21
WIRE2 0 192 12  0 0  45 16  H 20 V 21
WIRE2 0 147 10  0 0  47 14  H 61
WIRE2 255 96 13  0 0  47 16  H -119 V -21
WIRE2 255 39 8  0 0  48 11  H -184 V 21 H -41
WIRE2 255 51 10  0 0  43 12  H -116 V 21 V 21 V 21 H -11
```
</details>

---

### Sample 70: manhattan_eval_00033

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00033.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00033_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5781 |
| DICE | 0.7326 |
| BOUNDARY_F1 | 0.7225 |
| SKELETON_F1 | 0.6506 |
| ASSD | 2.2795 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 228 9  0 0  0 0  H -44 V -15 H -211
WIRE2 0 147 9  0 0  47 11  H 97 V -15
WIRE2 255 192 8  0 0  44 14  H -80
WIRE2 255 27 8  0 0  0 0  H -255
WIRE2 0 87 9  0 0  44 12  H 162 V 15
WIRE2 255 132 9  0 0  45 14  H -94 V -15
WIRE2 0 207 9  0 0  47 14  H 165 V 15
WIRE2 255 177 10  0 0  43 13  H -124 V 15 V 15 V 15 H -12
WIRE2 255 12 11  0 0  48 17  H -127 V 15
WIRE2 0 72 7  0 0  0 0  H 255
WIRE2 255 102 9  0 0  47 14  H -34 V 15
WIRE2 0 57 8  0 0  47 12  H 29
WIRE2 255 42 7  0 0  46 10  H -218 V 15
WIRE2 0 162 8  0 0  45 12  H 250
WIRE2 255 117 7  0 0  49 10  H -28 V -15
WIRE2 255 117 7  0 0  47 13  H -25 V -15 V -15 V -15 H -21
WIRE2 255 237 9  0 0  46 13  H -46 V -15 V -15 H -98
```
</details>

---

### Sample 71: manhattan_eval_00034

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00034.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00034_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3687 |
| DICE | 0.5388 |
| BOUNDARY_F1 | 0.4129 |
| SKELETON_F1 | 0.3044 |
| ASSD | 4.0480 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 7  0 0  48 11  H 204 V 16 V 16 H 25
WIRE2 0 236 12  0 0  45 15  H 189 V -16
WIRE2 0 108 7  0 0  46 10  H 80 V 16
WIRE2 0 140 11  0 0  47 17  H 76 V -16
WIRE2 255 124 9  0 0  49 14  H -129 V -16
WIRE2 0 76 10  0 0  46 13  H 178 V -16
WIRE2 255 28 8  0 0  46 11  H -138 V -16
WIRE2 255 44 10  0 0  0 0  H -255
WIRE2 0 12 10  0 0  46 16  H 55 V 16
WIRE2 0 92 10  0 0  49 16  H 128 V 16
WIRE2 0 156 8  0 0  45 12  H 41 V -16
WIRE2 0 172 8  0 0  46 13  H 40 V -16
WIRE2 0 188 11  0 0  45 14  H 45
WIRE2 255 220 7  0 0  43 11  H -25 V 16
```
</details>

---

### Sample 72: manhattan_eval_00035

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00035.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00035_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4380 |
| DICE | 0.6092 |
| BOUNDARY_F1 | 0.3739 |
| SKELETON_F1 | 0.1866 |
| ASSD | 3.6104 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 145 13  0 0  0 0  H 65 V -17 H 190
WIRE2 255 12 11  0 0  0 0  H -230 V 17 H -25
WIRE2 0 216 9  0 0  48 13  H 197 V 17
WIRE2 255 63 9  0 0  44 11  H -200 V 17
WIRE2 0 199 10  0 0  43 13  H 148 V -17 V -17 V -17 H 67
WIRE2 0 114 10  0 0  47 14  H 75 V -17 H 14
WIRE2 255 97 7  0 0  44 10  H -100 V 17 V 17 V 17 V 17
WIRE2 255 182 12  0 0  49 15  H -50 V -17
WIRE2 0 29 7  0 0  46 11  H 14 V 17 H 13
WIRE2 0 131 11  0 0  47 14  H 33
WIRE2 255 165 11  0 0  47 17  H -26 V -17 H -43
WIRE2 0 46 7  0 0  44 10  H 12
WIRE2 255 80 7  0 0  49 10  H -26 V 17 H -34
WIRE2 255 233 11  0 0  0 0  H -255
WIRE2 0 129 10  0 0  45 14  H 232 V 17 V 17 V 17 H 22
```
</details>

---

### Sample 73: manhattan_eval_00036

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00036.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00036_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4962 |
| DICE | 0.6633 |
| BOUNDARY_F1 | 0.5014 |
| SKELETON_F1 | 0.3646 |
| ASSD | 3.5443 |
| HD95 | 14.3909 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 38 7  0 0  49 10  H 116 V 13 V 13 V 13 H 116
WIRE2 0 64 7  0 0  43 10  H 135 V -13
WIRE2 255 181 9  0 0  47 12  H -206 V -13
WIRE2 255 207 10  0 0  46 16  H -174
WIRE2 0 129 7  0 0  46 11  H 132 V -13
WIRE2 0 168 11  0 0  0 0  H 255
WIRE2 255 194 10  0 0  47 13  H -188
WIRE2 255 116 9  0 0  46 15  H -72 V -13
WIRE2 0 12 10  0 0  48 15  H 122 V 13 V 13 V 13 V 13 H 101
WIRE2 0 233 11  0 0  48 16  H 30 V -13
WIRE2 255 103 10  0 0  47 14  H -218 V 13
WIRE2 0 155 10  0 0  44 14  H 146 V -13
WIRE2 0 142 7  0 0  44 13  H 33
WIRE2 255 77 11  0 0  48 15  H -60
WIRE2 255 25 13  0 0  49 18  H -31 V 13 V 13 H -14
WIRE2 255 220 9  0 0  44 15  H -28 V 13
WIRE2 0 90 10  0 0  46 13  H 46 V 13
WIRE2 0 51 11  0 0  46 13  H 87
WIRE2 0 10 8  0 0  43 11  H 75
```
</details>

---

### Sample 74: manhattan_eval_00037

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00037.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00037_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4393 |
| DICE | 0.6104 |
| BOUNDARY_F1 | 0.5945 |
| SKELETON_F1 | 0.5550 |
| ASSD | 3.3931 |
| HD95 | 19.4165 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 11  0 0  0 0  H 171 V 16 H 83
WIRE2 0 124 11  0 0  43 14  H 59 V -16
WIRE2 255 140 12  0 0  46 17  H -118 V 16
WIRE2 255 204 9  0 0  45 13  H -162 V 16
WIRE2 0 220 8  0 0  43 10  H 39 V 16
WIRE2 255 108 9  0 0  45 11  H -79 V -16
WIRE2 255 188 7  0 0  48 12  H -38 V -16
WIRE2 0 44 9  0 0  47 14  H 105 V -16
WIRE2 0 92 11  0 0  45 15  H 76
WIRE2 0 236 8  0 0  45 12  H 25 V -16
WIRE2 0 76 7  0 0  45 13  H 80
WIRE2 0 60 8  0 0  46 11  H 92 V 16
WIRE2 0 156 7  0 0  40 10  H 55 V -16 V -16 V -16 V -16
WIRE2 255 172 7  0 0  46 10  H -16
WIRE2 255 124 9  0 0  43 13  H -25 V 16 V 16 V 16 H -156
WIRE2 255 28 11  0 0  44 15  H -34 V -16
```
</details>

---

### Sample 75: manhattan_eval_00038

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00038.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00038_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6733 |
| DICE | 0.8048 |
| BOUNDARY_F1 | 0.7537 |
| SKELETON_F1 | 0.6571 |
| ASSD | 2.1378 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 9  0 0  0 0  H -255
WIRE2 0 120 8  0 0  48 10  H 85 V -12 V -12 H 121
WIRE2 255 204 7  0 0  46 12  H -101
WIRE2 0 72 11  0 0  46 17  H 50 V -12 H 169
WIRE2 255 216 7  0 0  45 10  H -137 V -12
WIRE2 255 192 9  0 0  46 12  H -179 V -12 V -12 H -42
WIRE2 0 108 10  0 0  45 16  H 25 V 12
WIRE2 0 48 11  0 0  0 0  H 175 V 12 H 80
WIRE2 0 24 8  0 0  49 13  H 157 V -12
WIRE2 255 228 11  0 0  44 14  H -48
WIRE2 0 156 10  0 0  0 0  H 255
WIRE2 255 84 13  0 0  45 15  H -39 V 12
WIRE2 255 144 9  0 0  47 14  H -135
WIRE2 255 36 8  0 0  0 0  H -255
WIRE2 0 132 9  0 0  49 15  H 183 V -12
WIRE2 255 12 10  0 0  46 13  H -46 V 12
WIRE2 0 96 11  0 0  44 14  H 26 V 12
WIRE2 0 168 10  0 0  46 13  H 52
WIRE2 255 60 13  0 0  44 16  H -14 V 12 V 12 V 12 V 12 H -34
```
</details>

---

### Sample 76: manhattan_eval_00039

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00039.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00039_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4499 |
| DICE | 0.6206 |
| BOUNDARY_F1 | 0.3424 |
| SKELETON_F1 | 0.2311 |
| ASSD | 3.6116 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 88 9  0 0  0 0  H 255
WIRE2 255 126 7  0 0  47 11  H -220
WIRE2 255 240 12  0 0  49 14  H -154 V -14 V -14 H -85
WIRE2 0 180 11  0 0  48 15  H 121
WIRE2 0 222 10  0 0  45 13  H 45
WIRE2 0 110 10  0 0  43 16  H 101 V 14
WIRE2 255 26 9  0 0  49 11  H -191 V -14
WIRE2 255 208 9  0 0  49 12  H -108 V 14 V 14 H -60
WIRE2 255 152 7  0 0  0 0  H -255
WIRE2 255 166 7  0 0  49 11  H -206
WIRE2 0 138 11  0 0  44 14  H 118 V -14
WIRE2 0 74 12  0 0  43 17  H 108
WIRE2 0 40 11  0 0  49 13  H 62 V -14
WIRE2 0 96 10  0 0  49 14  H 116
WIRE2 0 54 11  0 0  47 15  H 188 V 14
WIRE2 0 12 10  0 0  45 12  H 44
WIRE2 255 194 7  0 0  0 0  H -255
WIRE2 255 68 12  0 0  49 17  H -48 V 14
WIRE2 255 102 11  0 0  49 16  H -171 V 14
```
</details>

---

### Sample 77: manhattan_eval_00040

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00040.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00040_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5523 |
| DICE | 0.7116 |
| BOUNDARY_F1 | 0.5333 |
| SKELETON_F1 | 0.3630 |
| ASSD | 3.0142 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 8  0 0  45 10  H 229 V -15 H 15
WIRE2 255 222 10  0 0  47 16  H -116 V -15 H -138
WIRE2 0 237 10  0 0  0 0  H 255
WIRE2 255 192 9  0 0  47 12  H -254
WIRE2 0 12 12  0 0  49 18  H 234
WIRE2 255 177 12  0 0  47 18  H -72
WIRE2 255 162 11  0 0  48 15  H -233
WIRE2 255 132 10  0 0  46 15  H -210
WIRE2 0 102 13  0 0  48 17  H 170 V 15 H 12
WIRE2 255 72 9  0 0  44 15  H -25 V -15 V -15 V -15 H -59
WIRE2 0 57 12  0 0  44 18  H 212 V 15
WIRE2 0 87 13  0 0  43 15  H 27 V -15
WIRE2 255 147 9  0 0  46 14  H -33 V 15 H -48
WIRE2 255 27 11  0 0  48 17  H -83
WIRE2 0 207 10  0 0  44 15  H 85
WIRE2 0 42 7  0 0  49 10  H 22 V 15 V 15 V 15 H 143
WIRE2 0 102 13  0 0  43 16  H 169 V 15 V 15 V 15 V 15
WIRE2 0 21 12  0 0  44 16  H 46 V 15
```
</details>

---

### Sample 78: manhattan_eval_00041

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00041.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00041_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3977 |
| DICE | 0.5691 |
| BOUNDARY_F1 | 0.4601 |
| SKELETON_F1 | 0.3076 |
| ASSD | 3.3144 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 9  0 0  49 13  H -102 V 12
WIRE2 0 228 9  0 0  43 14  H 135
WIRE2 0 96 9  0 0  49 13  H 51 V 12
WIRE2 255 240 8  0 0  46 13  H -149 V -12 V -12 V -12 V -12 H -105
WIRE2 255 144 8  0 0  49 13  H -206 V -12
WIRE2 255 120 9  0 0  45 14  H -194 V -12
WIRE2 0 48 9  0 0  0 0  H 255
WIRE2 0 108 9  0 0  43 14  H 27 V 12
WIRE2 0 132 12  0 0  44 18  H 26 V -12
WIRE2 0 180 10  0 0  44 15  H 143
WIRE2 255 156 8  0 0  43 11  H -120 V -12 V -12 V -12 V -12 H -49
WIRE2 0 12 7  0 0  46 11  H 254
WIRE2 255 60 8  0 0  45 14  H -26 V -12
WIRE2 0 168 10  0 0  48 16  H 75 V 12 H 31
WIRE2 255 192 7  0 0  46 10  H -141
WIRE2 255 24 8  0 0  48 10  H -76 V -12 H -53
WIRE2 255 216 8  0 0  46 13  H -71
WIRE2 255 72 7  0 0  45 10  H -25 V -12
WIRE2 0 84 12  0 0  45 15  H 25 V 12
WIRE2 255 138 7  0 0  45 13  H -12
WIRE2 255 222 7  0 0  48 13  H -53 V -12
WIRE2 255 36 7  0 0  47 13  H -28 V -12 V -12 H -134
```
</details>

---

### Sample 79: manhattan_eval_00042

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00042.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00042_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7313 |
| DICE | 0.8448 |
| BOUNDARY_F1 | 0.7361 |
| SKELETON_F1 | 0.5265 |
| ASSD | 2.5046 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 8  0 0  0 0  H -255
WIRE2 255 12 8  0 0  0 0  H -255
WIRE2 0 132 7  0 0  46 11  H 86
WIRE2 0 96 9  0 0  0 0  H 99 V 12 H 156
WIRE2 0 108 11  0 0  0 0  H 255
WIRE2 255 156 12  0 0  43 18  H -172
WIRE2 255 144 11  0 0  44 14  H -99 V -12 H -24
WIRE2 0 48 10  0 0  43 14  H 117
WIRE2 255 120 10  0 0  0 0  H -255
WIRE2 255 216 11  0 0  0 0  H -255
WIRE2 0 36 8  0 0  43 13  H 123
WIRE2 255 84 9  0 0  0 0  H -255
WIRE2 255 60 13  0 0  47 17  H -57
WIRE2 255 72 11  0 0  49 17  H -72 V -12
WIRE2 255 228 11  0 0  43 16  H -234
WIRE2 255 24 12  0 0  46 17  H -121 V 12
WIRE2 255 192 10  0 0  40 12  H -49 V 12 V 12 H -184
WIRE2 255 204 10  0 0  45 15  H -27 V -12 V -12 H -17
WIRE2 255 240 8  0 0  0 0  H -255
WIRE2 255 168 12  0 0  45 17  H -130
```
</details>

---

### Sample 80: manhattan_eval_00043

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00043.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00043_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6134 |
| DICE | 0.7604 |
| BOUNDARY_F1 | 0.7005 |
| SKELETON_F1 | 0.6635 |
| ASSD | 2.7744 |
| HD95 | 19.0158 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 9  0 0  0 0  H 120 V 21 H 135
WIRE2 255 54 12  0 0  0 0  H -195 V 21 H -60
WIRE2 255 96 13  0 0  46 17  H -60
WIRE2 0 222 10  0 0  43 12  H 82
WIRE2 0 201 8  0 0  43 10  H 139 V 21 V 21 H 107
WIRE2 0 117 13  0 0  49 16  H 34 V -21
WIRE2 255 180 12  0 0  45 17  H -126
WIRE2 0 243 8  0 0  47 10  H 67
WIRE2 0 159 9  0 0  45 14  H 42 V 21
WIRE2 0 138 13  0 0  49 15  H 133 V -21 V -21 V -21 V -21
WIRE2 0 75 10  0 0  43 14  H 54
WIRE2 0 102 11  0 0  49 14  H 31 V -21
```
</details>

---

### Sample 81: manhattan_eval_00044

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00044.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00044_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5230 |
| DICE | 0.6868 |
| BOUNDARY_F1 | 0.4852 |
| SKELETON_F1 | 0.3020 |
| ASSD | 3.4371 |
| HD95 | 11.4018 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 38 10  0 0  44 13  H -108 V -13
WIRE2 0 220 13  0 0  47 15  H 124 V -13
WIRE2 0 233 7  0 0  46 12  H 188 V -13
WIRE2 255 116 10  0 0  44 16  H -78 V -13
WIRE2 255 129 7  0 0  47 11  H -207 V 13 V 13 V 13 V 13 H 124
WIRE2 0 25 10  0 0  48 15  H 72 V 13
WIRE2 0 51 10  0 0  44 14  H 75
WIRE2 255 12 12  0 0  44 17  H -42 V 13
WIRE2 0 142 9  0 0  47 14  H 75 V 13 V 13 H 12
WIRE2 255 77 10  0 0  43 14  H -197
WIRE2 255 181 8  0 0  44 13  H -48
WIRE2 255 103 11  0 0  46 15  H -82
WIRE2 0 64 10  0 0  40 15  H 192
WIRE2 0 194 8  0 0  0 0  H 255
WIRE2 255 90 13  0 0  48 16  H -147 V -13
WIRE2 255 168 9  0 0  43 14  H -123 V -13
WIRE2 255 155 11  0 0  46 15  H -86 V 13
WIRE2 0 207 8  0 0  43 10  H 108
WIRE2 0 138 8  0 0  49 13  H 89 V 13
WIRE2 0 12 10  0 0  44 14  H 71 V 13
```
</details>

---

### Sample 82: manhattan_eval_00045

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00045.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00045_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4633 |
| DICE | 0.6332 |
| BOUNDARY_F1 | 0.6304 |
| SKELETON_F1 | 0.4551 |
| ASSD | 2.4730 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 25 13  0 0  0 0  H 188 V 17 H 67
WIRE2 0 131 8  0 0  0 0  H 255
WIRE2 0 148 7  0 0  0 0  H 255
WIRE2 255 12 12  0 0  49 14  H -64 V 17
WIRE2 0 114 12  0 0  45 17  H 81
WIRE2 255 216 8  0 0  48 13  H -148 V 17 H -99
WIRE2 255 199 11  0 0  44 17  H -119
WIRE2 255 182 7  0 0  0 0  H -255
WIRE2 255 97 11  0 0  49 14  H -97 V -17
WIRE2 255 63 7  0 0  0 0  H -255
WIRE2 255 233 8  0 0  0 0  H -255
WIRE2 255 46 13  0 0  46 16  H -16
WIRE2 0 103 9  0 0  47 13  H 100 V 17
WIRE2 255 80 8  0 0  43 11  H -33 V -17 H -23
WIRE2 255 165 10  0 0  48 15  H -172
WIRE2 0 29 13  0 0  45 17  H 57
WIRE2 255 51 8  0 0  0 0  H -255
WIRE2 0 126 8  0 0  0 0  H 255
WIRE2 0 207 8  0 0  43 11  H 104 V 17 H 40
```
</details>

---

### Sample 83: manhattan_eval_00046

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00046.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00046_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4038 |
| DICE | 0.5753 |
| BOUNDARY_F1 | 0.3933 |
| SKELETON_F1 | 0.3417 |
| ASSD | 3.7432 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 31 13  0 0  0 0  H 133 V -19 V -19 H 13
WIRE2 0 50 11  0 0  46 15  H 104 V 19 V 19 H 44
WIRE2 0 12 10  0 0  43 12  H 28 V 19
WIRE2 255 114 10  0 0  44 14  H -96
WIRE2 0 183 7  0 0  45 13  H 110 V 19
WIRE2 255 240 8  0 0  48 13  H -121 V -19
WIRE2 255 221 12  0 0  43 17  H -164 V 19
WIRE2 0 202 9  0 0  44 13  H 40
WIRE2 0 164 11  0 0  0 0  H 255
WIRE2 0 145 11  0 0  46 14  H 120 V -19
WIRE2 0 88 9  0 0  49 12  H 200 V -19
WIRE2 0 69 10  0 0  44 15  H 172 V -19
WIRE2 0 126 8  0 0  46 12  H 116 V -19
```
</details>

---

### Sample 84: manhattan_eval_00047

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00047.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00047_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5865 |
| DICE | 0.7394 |
| BOUNDARY_F1 | 0.5171 |
| SKELETON_F1 | 0.2716 |
| ASSD | 2.9831 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 13  0 0  0 0  H -101 V 15 H -154
WIRE2 255 57 9  0 0  0 0  H -255
WIRE2 255 147 13  0 0  0 0  H -255
WIRE2 0 162 12  0 0  46 17  H 246
WIRE2 0 207 8  0 0  43 12  H 224 V 15 V 15 H 16
WIRE2 255 177 11  0 0  43 15  H -248
WIRE2 255 102 13  0 0  49 18  H -133 V -15
WIRE2 0 117 8  0 0  42 13  H 107
WIRE2 255 192 11  0 0  42 14  H -60
WIRE2 255 237 13  0 0  45 15  H -65 V -15 V -15 H -18
WIRE2 0 132 12  0 0  49 18  H 161
WIRE2 255 27 9  0 0  43 11  H -84
WIRE2 0 222 10  0 0  45 14  H 152 V 15 H 13
WIRE2 255 87 10  0 0  49 15  H -63
WIRE2 0 42 8  0 0  44 10  H 74
WIRE2 0 72 9  0 0  49 13  H 35 V -15 H 15
WIRE2 0 120 7  0 0  43 12  H 164 V 15
```
</details>

---

### Sample 85: manhattan_eval_00048

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00048.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00048_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4543 |
| DICE | 0.6248 |
| BOUNDARY_F1 | 0.3866 |
| SKELETON_F1 | 0.1913 |
| ASSD | 3.9527 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 228 9  0 0  0 0  H 142 V -12 V -12 V -12 H 113
WIRE2 255 120 12  0 0  47 16  H -222 V 12 V 12 V 12 V 12
WIRE2 255 60 8  0 0  0 0  H -255
WIRE2 255 156 8  0 0  45 12  H -68 V 12 V 12 V 12 H -12
WIRE2 0 204 9  0 0  48 14  H 135 V 12
WIRE2 255 144 10  0 0  46 15  H -145 V 12
WIRE2 255 168 8  0 0  48 14  H -118 V 12
WIRE2 0 240 8  0 0  43 12  H 213
WIRE2 255 12 7  0 0  47 13  H -253
WIRE2 255 84 8  0 0  48 11  H -34 V 12
WIRE2 255 72 12  0 0  45 18  H -168 V 12
WIRE2 255 180 7  0 0  47 13  H -19
WIRE2 255 108 10  0 0  45 16  H -52 V -12
WIRE2 255 96 13  0 0  47 15  H -30
WIRE2 0 48 10  0 0  48 14  H 253
WIRE2 255 36 9  0 0  47 13  H -40
WIRE2 255 216 8  0 0  43 12  H -125
WIRE2 255 24 7  0 0  43 13  H -42
WIRE2 255 132 12  0 0  48 17  H -147 V 12
```
</details>

---

### Sample 86: manhattan_eval_00049

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00049.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00049_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4856 |
| DICE | 0.6537 |
| BOUNDARY_F1 | 0.5029 |
| SKELETON_F1 | 0.3081 |
| ASSD | 2.8561 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 124 7  0 0  0 0  H -255
WIRE2 0 208 11  0 0  0 0  H 255
WIRE2 255 140 7  0 0  0 0  H -255
WIRE2 255 92 8  0 0  43 13  H -44 V -12
WIRE2 0 220 10  0 0  0 0  H 42 V 12 H 123
WIRE2 0 12 11  0 0  47 13  H 202
WIRE2 255 156 9  0 0  46 12  H -108 V -12 V -12 V -12 H -43
WIRE2 255 188 10  0 0  0 0  H -255
WIRE2 0 100 8  0 0  44 13  H 181 V -12
WIRE2 255 236 7  0 0  42 13  H -41 V -12
WIRE2 0 60 8  0 0  46 14  H 150 V 12
WIRE2 255 44 12  0 0  0 0  H -255
WIRE2 255 172 9  0 0  0 0  H -255
WIRE2 255 28 11  0 0  48 14  H -22 V -12
WIRE2 0 116 10  0 0  46 15  H 58 V -12
WIRE2 0 76 10  0 0  48 13  H 46
WIRE2 0 36 9  0 0  49 11  H 186 V -12 H 12
WIRE2 0 26 9  0 0  48 14  H 184 V -12 H 20
WIRE2 255 52 8  0 0  44 11  H -118 V -12
```
</details>

---

### Sample 87: manhattan_eval_00050

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00050.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00050_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4139 |
| DICE | 0.5854 |
| BOUNDARY_F1 | 0.4750 |
| SKELETON_F1 | 0.3630 |
| ASSD | 3.4700 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 44 9  0 0  48 12  H 126
WIRE2 255 208 10  0 0  48 13  H -158 V 16
WIRE2 255 188 11  0 0  48 16  H -75 V 16
WIRE2 255 220 10  0 0  45 15  H -129 V 16
WIRE2 0 60 7  0 0  48 13  H 26 V 16
WIRE2 0 108 7  0 0  49 13  H 81 V -16 V -16 V -16 V -16 H 29
WIRE2 255 12 9  0 0  46 14  H -206 V 16
WIRE2 255 28 8  0 0  49 10  H -65 V 16
WIRE2 0 124 7  0 0  49 10  H 141
WIRE2 255 140 8  0 0  43 12  H -168
WIRE2 0 172 13  0 0  44 15  H 32 V 16 V 16 V 16 H 166
WIRE2 255 156 8  0 0  47 11  H -140 V -16
WIRE2 0 12 7  0 0  43 13  H 25 V 16
WIRE2 255 76 8  0 0  49 11  H -121 V -16
WIRE2 0 92 10  0 0  48 15  H 43 V -16
WIRE2 0 236 8  0 0  46 10  H 201 V -16
WIRE2 255 196 12  0 0  47 16  H -43
WIRE2 0 132 8  0 0  49 10  H 82
WIRE2 0 148 13  0 0  47 16  H 33 V -16
```
</details>

---

### Sample 88: manhattan_eval_00051

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00051.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00051_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3325 |
| DICE | 0.4991 |
| BOUNDARY_F1 | 0.3801 |
| SKELETON_F1 | 0.1940 |
| ASSD | 4.8984 |
| HD95 | 22.4722 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 9  0 0  49 12  H -234
WIRE2 255 222 12  0 0  45 17  H -71 V -24
WIRE2 255 120 7  0 0  46 12  H -165 V -24
WIRE2 255 240 11  0 0  0 0  H -255
WIRE2 255 24 12  0 0  48 17  H -28 V 24 V 24 H -20
WIRE2 255 96 11  0 0  45 15  H -78
WIRE2 0 204 11  0 0  49 14  H 61 V -24
WIRE2 255 156 7  0 0  47 10  H -157 V -24
WIRE2 255 48 7  0 0  46 10  H -20
WIRE2 255 132 8  0 0  46 12  H -57
WIRE2 255 216 11  0 0  44 16  H -46
WIRE2 255 72 8  0 0  46 13  H -137 V -24
WIRE2 255 108 7  0 0  45 11  H -111 V -24
WIRE2 255 12 11  0 0  49 13  H -28 V 24 H -153 V -24
WIRE2 0 228 12  0 0  45 18  H 61 V -24
```
</details>

---

### Sample 89: manhattan_eval_00052

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00052.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00052_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5286 |
| DICE | 0.6916 |
| BOUNDARY_F1 | 0.6365 |
| SKELETON_F1 | 0.6268 |
| ASSD | 3.2628 |
| HD95 | 21.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 44 8  0 0  44 13  H -30 V -16
WIRE2 0 124 11  0 0  48 14  H 137 V 16
WIRE2 255 220 7  0 0  45 12  H -122 V 16 H -129
WIRE2 0 204 13  0 0  49 15  H 62 V 16
WIRE2 0 28 10  0 0  49 15  H 63 V -16
WIRE2 0 172 7  0 0  46 13  H 17 V -16 V -16 H 87
WIRE2 255 108 10  0 0  45 16  H -164 V -16 V -16 H -41
WIRE2 0 188 11  0 0  44 17  H 176
WIRE2 255 12 10  0 0  43 15  H -64 V 16 V 16 H -12
WIRE2 255 60 9  0 0  49 15  H -194 V 16 V 16 V 16 H -26
WIRE2 255 92 8  0 0  43 12  H -67 V -16
WIRE2 0 156 13  0 0  43 15  H 137 V -16
WIRE2 0 236 7  0 0  43 13  H 25 V -16
WIRE2 0 140 12  0 0  47 15  H 112
WIRE2 255 76 7  0 0  43 10  H -43
WIRE2 0 196 12  0 0  44 17  H 25 V 16
WIRE2 0 116 13  0 0  44 18  H 27 V -16 V -16 V -16 H 11
```
</details>

---

### Sample 90: manhattan_eval_00053

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00053.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00053_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4317 |
| DICE | 0.6031 |
| BOUNDARY_F1 | 0.4071 |
| SKELETON_F1 | 0.2444 |
| ASSD | 3.9773 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 180 10  0 0  47 15  H 27 V -12 V -12 H 40
WIRE2 255 204 11  0 0  45 16  H -25 V 12
WIRE2 0 156 12  0 0  48 15  H 102 V 12
WIRE2 255 84 10  0 0  49 13  H -72 V -12
WIRE2 255 108 13  0 0  47 15  H -134 V -12 V -12 V -12 V -12
WIRE2 255 120 11  0 0  44 16  H -125 V -12
WIRE2 0 24 13  0 0  43 16  H 189 V 12 V 12 H 35
WIRE2 255 96 9  0 0  46 11  H -69 V 12
WIRE2 0 216 11  0 0  47 17  H 82 V -12 V -12 V -12 V -12 H 20
WIRE2 0 36 13  0 0  48 16  H 121
WIRE2 255 144 8  0 0  47 10  H -58 V -12
WIRE2 255 48 11  0 0  47 13  H -35
WIRE2 0 60 11  0 0  46 14  H 52 V -12 V -12 V -12 H 103
WIRE2 255 12 8  0 0  46 12  H -73 V 12 H -10
WIRE2 255 192 10  0 0  46 15  H -50 V 12
WIRE2 255 168 11  0 0  43 15  H -116 V 12
WIRE2 0 132 13  0 0  44 17  H 53 V 12
WIRE2 255 228 7  0 0  0 0  H -255
WIRE2 0 204 7  0 0  46 11  H 41 V 12 V 12 V 12 H 12
```
</details>

---

### Sample 91: manhattan_eval_00054

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00054.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00054_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4823 |
| DICE | 0.6508 |
| BOUNDARY_F1 | 0.5498 |
| SKELETON_F1 | 0.3932 |
| ASSD | 2.6230 |
| HD95 | 9.0554 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 177 7  0 0  44 10  H 200 V -15
WIRE2 0 192 12  0 0  0 0  H 255
WIRE2 0 162 7  0 0  43 10  H 124 V -15 V -15 H 35
WIRE2 0 102 7  0 0  46 11  H 143 V -15
WIRE2 0 132 7  0 0  47 13  H 211
WIRE2 255 147 11  0 0  43 17  H -105
WIRE2 255 12 8  0 0  45 10  H -226 V 15 H -27
WIRE2 0 72 7  0 0  47 13  H 120 V 15
WIRE2 0 42 11  0 0  47 16  H 97 V -15
WIRE2 0 87 7  0 0  48 12  H 80
WIRE2 255 207 7  0 0  45 11  H -142 V -15
WIRE2 0 237 8  0 0  0 0  H 255
WIRE2 255 117 7  0 0  43 13  H -114 V 15
WIRE2 255 27 8  0 0  43 10  H -85
WIRE2 0 57 11  0 0  43 17  H 95 V -15
WIRE2 255 62 11  0 0  46 15  H -133 V 15
WIRE2 0 222 9  0 0  43 12  H 63 V -15
WIRE2 255 182 8  0 0  49 13  H -60
WIRE2 0 117 13  0 0  48 18  H 115 V -15
```
</details>

---

### Sample 92: manhattan_eval_00055

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00055.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00055_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5538 |
| DICE | 0.7128 |
| BOUNDARY_F1 | 0.7074 |
| SKELETON_F1 | 0.7223 |
| ASSD | 2.5329 |
| HD95 | 16.8038 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 8  0 0  0 0  H 255
WIRE2 255 202 8  0 0  44 11  H -68 V 19 H -185
WIRE2 255 31 12  0 0  48 17  H -148
WIRE2 255 107 11  0 0  46 15  H -251
WIRE2 0 183 7  0 0  45 11  H 154
WIRE2 255 240 9  0 0  44 12  H -131 V -19 V -19 H -119
WIRE2 255 69 11  0 0  44 16  H -172 V 19
WIRE2 0 88 12  0 0  49 18  H 42
WIRE2 0 50 7  0 0  0 0  H 255
WIRE2 0 164 9  0 0  43 14  H 91 V -19
WIRE2 0 221 7  0 0  45 10  H 202 V -19 V -19 V -19 H 23
WIRE2 255 126 10  0 0  49 14  H -79
WIRE2 0 145 8  0 0  43 13  H 40 V -19
```
</details>

---

### Sample 93: manhattan_eval_00056

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00056.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00056_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5496 |
| DICE | 0.7094 |
| BOUNDARY_F1 | 0.6082 |
| SKELETON_F1 | 0.5287 |
| ASSD | 3.4749 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 162 11  0 0  0 0  H 235 V 15 H 20
WIRE2 0 207 11  0 0  47 15  H 145 V 15 V 15 H 95
WIRE2 0 27 9  0 0  49 12  H 206 V 15
WIRE2 0 222 11  0 0  48 16  H 74 V -15 H 17
WIRE2 0 117 12  0 0  48 15  H 36 V -15
WIRE2 0 102 13  0 0  47 16  H 17 V 15
WIRE2 255 147 10  0 0  47 15  H -32 V 15
WIRE2 255 12 10  0 0  44 13  H -25 V 15
WIRE2 0 177 8  0 0  49 13  H 136
WIRE2 0 87 11  0 0  44 16  H 25 V 15
WIRE2 255 42 9  0 0  47 13  H -25 V 15
WIRE2 0 192 12  0 0  44 17  H 161 V -15 H 10
WIRE2 255 132 11  0 0  44 16  H -35 V 15
WIRE2 0 72 11  0 0  47 14  H 229 V -15 V -15 H 18
WIRE2 255 57 7  0 0  49 10  H -134
WIRE2 255 237 7  0 0  46 11  H -66
WIRE2 255 177 8  0 0  43 12  H -19
WIRE2 255 126 10  0 0  43 14  H -169 V 15
WIRE2 0 216 12  0 0  49 17  H 104
WIRE2 0 132 13  0 0  47 16  H 25 V 15 V 15 V 15 H 104
```
</details>

---

### Sample 94: manhattan_eval_00057

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00057.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00057_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5648 |
| DICE | 0.7219 |
| BOUNDARY_F1 | 0.7004 |
| SKELETON_F1 | 0.6688 |
| ASSD | 3.2274 |
| HD95 | 24.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 9  0 0  40 14  H -88 V 15
WIRE2 255 237 7  0 0  46 10  H -61
WIRE2 255 27 10  0 0  45 16  H -38 V -15 H -47
WIRE2 0 147 8  0 0  0 0  H 255
WIRE2 255 162 7  0 0  0 0  H -255
WIRE2 255 117 9  0 0  48 15  H -112 V -15 V -15 H -29
WIRE2 0 72 9  0 0  43 15  H 158 V -15 V -15 V -15 V -15
WIRE2 255 57 13  0 0  45 19  H -63 V 15
WIRE2 0 102 12  0 0  43 15  H 110 V -15
WIRE2 255 132 9  0 0  49 12  H -147
WIRE2 255 192 11  0 0  44 14  H -119 V -15
WIRE2 255 42 12  0 0  46 15  H -45
WIRE2 255 177 10  0 0  49 15  H -80
WIRE2 255 12 8  0 0  46 11  H -36
WIRE2 0 87 10  0 0  47 14  H 50 V 15
WIRE2 255 207 8  0 0  49 12  H -71
```
</details>

---

### Sample 95: manhattan_eval_00058

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00058.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00058_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4723 |
| DICE | 0.6415 |
| BOUNDARY_F1 | 0.3788 |
| SKELETON_F1 | 0.2153 |
| ASSD | 3.3279 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 216 11  0 0  0 0  H 255
WIRE2 0 180 7  0 0  45 12  H 162
WIRE2 255 240 9  0 0  0 0  H -255
WIRE2 255 204 10  0 0  0 0  H -255
WIRE2 0 168 8  0 0  43 11  H 129 V -12
WIRE2 0 12 12  0 0  45 17  H 227 V 12
WIRE2 255 156 10  0 0  45 15  H -254
WIRE2 255 96 11  0 0  44 15  H -69
WIRE2 255 48 9  0 0  47 15  H -87
WIRE2 0 84 9  0 0  42 14  H 134 V 12
WIRE2 255 192 9  0 0  43 12  H -110 V -12
WIRE2 255 120 11  0 0  49 16  H -218 V -12 V -12 V -12 V -12
WIRE2 0 132 9  0 0  46 13  H 166
WIRE2 255 144 9  0 0  48 14  H -33 V -12
WIRE2 0 24 9  0 0  48 14  H 76
WIRE2 0 60 13  0 0  46 16  H 46 V -12
WIRE2 0 36 7  0 0  0 0  H 255
WIRE2 255 108 11  0 0  47 15  H -172
```
</details>

---

### Sample 96: manhattan_eval_00059

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00059.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00059_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4098 |
| DICE | 0.5814 |
| BOUNDARY_F1 | 0.4632 |
| SKELETON_F1 | 0.3166 |
| ASSD | 3.1854 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 240 9  0 0  0 0  H -186 V -15 H -69
WIRE2 255 225 8  0 0  0 0  H -255
WIRE2 255 195 8  0 0  48 10  H -145 V -15
WIRE2 0 207 7  0 0  48 10  H 208
WIRE2 0 165 11  0 0  0 0  H 255
WIRE2 0 27 10  0 0  44 13  H 200
WIRE2 255 102 10  0 0  47 14  H -231
WIRE2 255 132 12  0 0  49 15  H -40 V -15
WIRE2 255 177 13  0 0  46 19  H -169 V 15
WIRE2 0 42 10  0 0  0 0  H 188 V -15 H 67
WIRE2 255 117 13  0 0  47 18  H -25 V 15
WIRE2 255 72 12  0 0  44 16  H -58 V 15
WIRE2 0 12 11  0 0  48 14  H 21
WIRE2 0 87 7  0 0  49 13  H 112 V 15
WIRE2 0 147 13  0 0  49 16  H 152 V -15 H 50
WIRE2 0 138 13  0 0  44 18  H 54
WIRE2 255 57 8  0 0  44 12  H -223 V 15
WIRE2 255 12 11  0 0  45 15  H -43 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 97: manhattan_eval_00060

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00060.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00060_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5847 |
| DICE | 0.7379 |
| BOUNDARY_F1 | 0.5336 |
| SKELETON_F1 | 0.4057 |
| ASSD | 3.1535 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 9  0 0  0 0  H 255
WIRE2 0 96 7  0 0  0 0  H 255
WIRE2 255 144 9  0 0  43 11  H -190 V 12
WIRE2 0 180 12  0 0  48 16  H 44 V -12
WIRE2 255 216 9  0 0  45 11  H -192
WIRE2 0 192 13  0 0  44 15  H 251
WIRE2 0 24 7  0 0  43 11  H 161
WIRE2 255 132 12  0 0  49 18  H -211 V -12
WIRE2 255 156 9  0 0  43 11  H -40
WIRE2 0 228 12  0 0  46 18  H 46 V 12
WIRE2 255 108 11  0 0  0 0  H -255
WIRE2 0 48 7  0 0  45 10  H 87 V 12
WIRE2 255 60 8  0 0  49 14  H -134
WIRE2 255 72 8  0 0  47 14  H -154 V 12 H -96
WIRE2 0 204 9  0 0  46 13  H 44
WIRE2 0 168 10  0 0  45 15  H 98 V 12
WIRE2 255 36 13  0 0  49 19  H -38 V 12
WIRE2 0 120 12  0 0  44 15  H 178 V -12
WIRE2 0 240 13  0 0  48 17  H 26 V -12
```
</details>

---

### Sample 98: manhattan_eval_00061

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00061.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00061_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5475 |
| DICE | 0.7076 |
| BOUNDARY_F1 | 0.4230 |
| SKELETON_F1 | 0.3662 |
| ASSD | 4.3522 |
| HD95 | 22.0011 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 120 11  0 0  49 15  H -170
WIRE2 255 204 7  0 0  47 11  H -202
WIRE2 255 156 8  0 0  49 13  H -151 V -12
WIRE2 0 12 12  0 0  0 0  H 255
WIRE2 255 24 11  0 0  46 16  H -144
WIRE2 255 132 10  0 0  44 16  H -82 V 12 H -166
WIRE2 0 144 7  0 0  40 13  H 40 V 12
WIRE2 0 192 10  0 0  43 15  H 234
WIRE2 0 180 8  0 0  46 14  H 169 V 12
WIRE2 255 96 10  0 0  48 13  H -198 V 12
WIRE2 255 168 7  0 0  46 10  H -178
WIRE2 255 108 12  0 0  47 18  H -17 V -12
WIRE2 0 228 12  0 0  45 17  H 138 V -12
WIRE2 255 48 13  0 0  45 16  H -255
WIRE2 255 216 7  0 0  43 10  H -88
WIRE2 0 72 12  0 0  45 16  H 141 V -12
WIRE2 0 84 11  0 0  47 15  H 190
WIRE2 0 36 13  0 0  46 17  H 96 V -12
WIRE2 0 60 10  0 0  47 14  H 145 V -12 V -12 V -12 V -12
```
</details>

---

### Sample 99: manhattan_eval_00062

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00062.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00062_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5421 |
| DICE | 0.7030 |
| BOUNDARY_F1 | 0.6040 |
| SKELETON_F1 | 0.5658 |
| ASSD | 3.1168 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 152 11  0 0  49 14  H 133 V 14
WIRE2 255 236 11  0 0  47 14  H -200 V -14
WIRE2 255 194 8  0 0  45 10  H -142 V 14
WIRE2 0 26 8  0 0  43 14  H 97 V 14 V 14 H 142
WIRE2 255 12 13  0 0  43 16  H -68 V 14 V 14 H -51
WIRE2 255 208 8  0 0  46 14  H -75
WIRE2 0 138 7  0 0  45 13  H 244
WIRE2 0 110 8  0 0  47 13  H 26 V -14
WIRE2 0 68 8  0 0  44 11  H 55 V 14 V 14 V 14 H 137
WIRE2 0 96 7  0 0  44 11  H 32 V -14 V -14 V -14 V -14
WIRE2 0 40 10  0 0  46 14  H 54 V -14
WIRE2 0 180 11  0 0  46 16  H 155 V 14
WIRE2 255 124 12  0 0  43 17  H -65 V 14
WIRE2 0 166 11  0 0  48 16  H 67
WIRE2 255 222 11  0 0  49 15  H -37 V -14 V -14 H -33
WIRE2 255 54 11  0 0  46 16  H -153 V -14 V -14 H -33
WIRE2 255 82 12  0 0  49 18  H -39 V 14 H -11
```
</details>

---

### Sample 100: manhattan_eval_00063

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00063.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00063_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4819 |
| DICE | 0.6504 |
| BOUNDARY_F1 | 0.6304 |
| SKELETON_F1 | 0.4630 |
| ASSD | 2.6640 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 124 10  0 0  0 0  H 255
WIRE2 0 156 11  0 0  0 0  H 255
WIRE2 255 208 11  0 0  45 13  H -152 V 14 V 14
WIRE2 255 180 11  0 0  43 15  H -17
WIRE2 255 194 7  0 0  46 10  H -244
WIRE2 255 110 10  0 0  47 13  H -142 V -14 V -14 V -14 V -14
WIRE2 0 76 11  0 0  0 0  H 255
WIRE2 0 26 8  0 0  43 11  H 251
WIRE2 255 12 12  0 0  49 16  H -55 V 14 V 14 H -20
WIRE2 0 166 13  0 0  45 15  H 84
WIRE2 0 222 8  0 0  43 14  H 130 V 14
WIRE2 255 236 10  0 0  43 12  H -47 V -14 V -14 H -93
WIRE2 255 92 12  0 0  45 18  H -73 V 14
WIRE2 255 138 10  0 0  45 15  H -41 V 14 H -85
WIRE2 0 62 7  0 0  44 11  H 129
WIRE2 255 40 7  0 0  48 10  H -58
WIRE2 255 54 8  0 0  46 14  H -59 V -14
WIRE2 0 142 12  0 0  45 17  H 44 V 14 H 94
WIRE2 0 172 11  0 0  48 16  H 70 V 14
WIRE2 255 28 7  0 0  46 13  H -33
WIRE2 0 36 7  0 0  48 10  H 78 V 14 H 104
```
</details>

---

### Sample 101: manhattan_eval_00064

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00064.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00064_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5807 |
| DICE | 0.7347 |
| BOUNDARY_F1 | 0.7310 |
| SKELETON_F1 | 0.6952 |
| ASSD | 2.3243 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 155 8  0 0  0 0  H -204 V 17 V 17 H -51
WIRE2 255 46 10  0 0  48 14  H -195 V -17
WIRE2 0 29 7  0 0  43 11  H 25 V 17
WIRE2 0 114 8  0 0  43 12  H 176
WIRE2 0 131 7  0 0  0 0  H 255
WIRE2 0 63 13  0 0  49 18  H 32 V -17
WIRE2 255 182 10  0 0  44 14  H -195
WIRE2 0 216 8  0 0  46 13  H 53
WIRE2 255 80 12  0 0  49 18  H -170 V -17
WIRE2 255 199 8  0 0  48 11  H -189
WIRE2 255 97 7  0 0  0 0  H -255
WIRE2 255 233 13  0 0  47 17  H -43 V -17 V -17 V -17 V -17 H -101
WIRE2 0 12 13  0 0  44 18  H 52
WIRE2 0 168 8  0 0  45 11  H 64 V -17 V -17 V -17 V -17 V -17
```
</details>

---

### Sample 102: manhattan_eval_00065

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00065.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00065_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5623 |
| DICE | 0.7198 |
| BOUNDARY_F1 | 0.4525 |
| SKELETON_F1 | 0.4088 |
| ASSD | 3.0459 |
| HD95 | 8.9610 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 36 8  0 0  0 0  H 86 V -12 V -12 H 169
WIRE2 0 12 12  0 0  44 15  H 121 V 12
WIRE2 0 108 8  0 0  46 13  H 198 V -12
WIRE2 255 180 9  0 0  0 0  H -255
WIRE2 0 120 9  0 0  46 12  H 252
WIRE2 0 24 7  0 0  43 12  H 84 V -12
WIRE2 255 156 10  0 0  0 0  H -255
WIRE2 255 60 11  0 0  0 0  H -255
WIRE2 255 144 11  0 0  0 0  H -255
WIRE2 0 228 11  0 0  43 15  H 56
WIRE2 255 84 8  0 0  43 11  H -45
WIRE2 255 204 11  0 0  47 16  H -182 V 12 H -19
WIRE2 255 192 11  0 0  46 13  H -87
WIRE2 0 132 10  0 0  0 0  H 255
WIRE2 255 48 9  0 0  0 0  H -255
WIRE2 255 168 7  0 0  45 11  H -58
WIRE2 0 96 10  0 0  46 13  H 179 V -12
WIRE2 0 216 11  0 0  49 15  H 55
WIRE2 255 240 11  0 0  0 0  H -255
```
</details>

---

### Sample 103: manhattan_eval_00066

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00066.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00066_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6239 |
| DICE | 0.7684 |
| BOUNDARY_F1 | 0.7357 |
| SKELETON_F1 | 0.7046 |
| ASSD | 2.6191 |
| HD95 | 16.0250 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 138 12  0 0  0 0  H 255
WIRE2 0 180 11  0 0  44 13  H 56 V 21 H 103
WIRE2 0 159 8  0 0  0 0  H 255
WIRE2 0 201 11  0 0  44 13  H 18 V 21
WIRE2 0 33 12  0 0  47 17  H 109 V -21
WIRE2 0 117 10  0 0  46 16  H 73
WIRE2 0 75 13  0 0  47 16  H 169 V -21
WIRE2 0 96 9  0 0  0 0  H 255
WIRE2 0 222 9  0 0  40 12  H 21 V 21
WIRE2 0 12 10  0 0  43 15  H 46
WIRE2 0 54 11  0 0  49 15  H 55
WIRE2 255 243 10  0 0  49 14  H -16
WIRE2 255 192 10  0 0  49 14  H -75 V -21
```
</details>

---

### Sample 104: manhattan_eval_00067

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00067.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00067_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3750 |
| DICE | 0.5455 |
| BOUNDARY_F1 | 0.3917 |
| SKELETON_F1 | 0.1638 |
| ASSD | 4.0366 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 7  0 0  46 10  H 212
WIRE2 0 182 10  0 0  48 16  H 143 V 17
WIRE2 255 216 13  0 0  43 15  H -82 V -17 H -25
WIRE2 0 46 10  0 0  44 14  H 159 V -17
WIRE2 0 80 8  0 0  47 12  H 35 V 17
WIRE2 255 12 13  0 0  48 15  H -56 V 17 V 17 H -171
WIRE2 0 233 9  0 0  47 14  H 92 V 17
WIRE2 255 238 8  0 0  43 11  H -71 V -17 H -16
WIRE2 0 29 12  0 0  45 17  H 69
WIRE2 255 165 10  0 0  43 15  H -124 V 17
WIRE2 255 63 11  0 0  44 17  H -163
WIRE2 255 199 12  0 0  45 17  H -55 V -17
WIRE2 255 148 13  0 0  47 15  H -222
WIRE2 255 131 12  0 0  43 17  H -131
WIRE2 0 103 9  0 0  45 14  H 27 V -17 H 65 V -17
WIRE2 0 90 7  0 0  48 11  H 27 V -17 H 30
```
</details>

---

### Sample 105: manhattan_eval_00068

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00068.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00068_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6581 |
| DICE | 0.7938 |
| BOUNDARY_F1 | 0.6690 |
| SKELETON_F1 | 0.5600 |
| ASSD | 3.1138 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 228 7  0 0  47 11  H -147
WIRE2 0 132 12  0 0  42 17  H 157 V 12
WIRE2 255 120 8  0 0  46 12  H -161
WIRE2 255 180 11  0 0  0 0  H -255
WIRE2 255 204 13  0 0  49 18  H -95
WIRE2 0 156 11  0 0  48 16  H 254
WIRE2 0 72 9  0 0  49 14  H 222 V -12
WIRE2 255 216 13  0 0  45 16  H -87 V 12
WIRE2 0 48 12  0 0  45 15  H 125 V -12
WIRE2 255 108 11  0 0  48 17  H -53 V -12 H -200
WIRE2 0 168 12  0 0  0 0  H 255
WIRE2 255 24 8  0 0  47 13  H -102 V 12
WIRE2 0 12 8  0 0  49 13  H 55
WIRE2 255 84 11  0 0  49 15  H -185 V -12
WIRE2 255 192 12  0 0  43 16  H -142 V -12
WIRE2 255 144 11  0 0  47 14  H -35
WIRE2 255 36 9  0 0  45 14  H -131
WIRE2 0 96 8  0 0  45 10  H 19
WIRE2 255 12 8  0 0  43 12  H -174 V 12
WIRE2 0 60 7  0 0  47 10  H 69 V -12
```
</details>

---

### Sample 106: manhattan_eval_00069

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00069.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00069_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6952 |
| DICE | 0.8202 |
| BOUNDARY_F1 | 0.7557 |
| SKELETON_F1 | 0.6457 |
| ASSD | 2.0895 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 144 7  0 0  46 10  H 59 V -12
WIRE2 255 180 8  0 0  0 0  H -255
WIRE2 0 84 7  0 0  47 11  H 128 V -12
WIRE2 0 192 8  0 0  46 12  H 152 V -12 V -12 H 71
WIRE2 0 120 10  0 0  0 0  H 255
WIRE2 255 216 10  0 0  48 13  H -31 V 12
WIRE2 255 12 8  0 0  46 14  H -187 V 12
WIRE2 0 48 9  0 0  0 0  H 255
WIRE2 255 168 10  0 0  45 13  H -40
WIRE2 0 72 12  0 0  45 15  H 203
WIRE2 255 24 9  0 0  46 14  H -25 V 12
WIRE2 0 240 11  0 0  44 13  H 86 V -12
WIRE2 255 36 10  0 0  44 16  H -64 V -12
WIRE2 255 108 9  0 0  44 13  H -155 V -12
WIRE2 255 96 10  0 0  47 15  H -85 V -12
WIRE2 0 204 11  0 0  0 0  H 255
WIRE2 255 156 11  0 0  46 15  H -207
WIRE2 255 60 13  0 0  48 18  H -143
WIRE2 255 132 10  0 0  47 16  H -145 V 12
WIRE2 255 228 11  0 0  48 15  H -27 V 12
WIRE2 255 18 11  0 0  44 14  H -18
```
</details>

---

### Sample 107: manhattan_eval_00070

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00070.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00070_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3877 |
| DICE | 0.5588 |
| BOUNDARY_F1 | 0.4483 |
| SKELETON_F1 | 0.1988 |
| ASSD | 3.1701 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 168 10  0 0  0 0  H -255
WIRE2 255 12 7  0 0  44 9  H -94 V 17 V 17 V 17 H -156
WIRE2 0 142 10  0 0  49 16  H 81 V 17
WIRE2 255 216 10  0 0  44 15  H -58 V -17 H -183
WIRE2 255 29 11  0 0  49 15  H -57
WIRE2 0 63 10  0 0  43 16  H 161 V -17 V -17 V -17 V -17
WIRE2 255 46 13  0 0  49 17  H -167 V -17
WIRE2 255 97 10  0 0  44 15  H -208 V 17
WIRE2 0 182 8  0 0  44 10  H 136 V 17
WIRE2 255 199 9  0 0  43 12  H -56
WIRE2 255 131 8  0 0  43 11  H -208
WIRE2 255 80 12  0 0  44 15  H -188 V 17
WIRE2 255 114 10  0 0  45 14  H -147
WIRE2 255 233 10  0 0  47 14  H -58 V -17 H -29
WIRE2 0 240 10  0 0  43 14  H 135 V -17
```
</details>

---

### Sample 108: manhattan_eval_00071

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00071.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00071_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3799 |
| DICE | 0.5506 |
| BOUNDARY_F1 | 0.3430 |
| SKELETON_F1 | 0.1703 |
| ASSD | 5.4691 |
| HD95 | 25.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 13  0 0  48 18  H -25 V 14 V 14 V 14 V 14 H -68
WIRE2 255 180 11  0 0  45 15  H -39 V -14
WIRE2 0 40 9  0 0  45 13  H 99 V 14 V 14 V 14 H 105
WIRE2 255 194 11  0 0  45 15  H -38 V -14
WIRE2 255 152 10  0 0  46 14  H -25 V 14 V 14 V 14 V 14 H -22
WIRE2 255 26 10  0 0  45 15  H -25 V 14 V 14 V 14 V 14 H -14
WIRE2 255 110 10  0 0  46 16  H -178 V 14
WIRE2 0 68 13  0 0  43 16  H 101
WIRE2 255 208 12  0 0  47 16  H -33 V -14
WIRE2 255 166 13  0 0  48 15  H -23 V -14 V -14 V -14 V -14
WIRE2 0 222 7  0 0  49 10  H 164 V 14
WIRE2 255 96 10  0 0  45 13  H -25 V -14
WIRE2 0 138 11  0 0  48 16  H 217
WIRE2 255 124 10  0 0  49 16  H -131 V 14
WIRE2 255 82 9  0 0  46 12  H -218
WIRE2 255 236 10  0 0  47 14  H -154
WIRE2 255 116 7  0 0  44 11  H -120 V 14
WIRE2 0 54 10  0 0  47 15  H 94
WIRE2 0 216 7  0 0  43 10  H 102
WIRE2 255 12 13  0 0  45 18  H -27 V 14 V 14 V 14 V 14 H -21
WIRE2 0 188 11  0 0  48 16  H 168 V 14 V 14 H 14
```
</details>

---

### Sample 109: manhattan_eval_00072

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00072.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00072_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5567 |
| DICE | 0.7152 |
| BOUNDARY_F1 | 0.4431 |
| SKELETON_F1 | 0.3315 |
| ASSD | 4.1523 |
| HD95 | 16.7331 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 13  0 0  0 0  H 255
WIRE2 255 12 7  0 0  0 0  H -255
WIRE2 0 168 13  0 0  47 16  H 190
WIRE2 255 120 11  0 0  0 0  H -255
WIRE2 0 228 7  0 0  45 10  H 114
WIRE2 0 72 13  0 0  0 0  H 255
WIRE2 255 156 8  0 0  49 10  H -104 V 12
WIRE2 255 180 10  0 0  49 12  H -254
WIRE2 255 132 11  0 0  45 17  H -169
WIRE2 255 24 7  0 0  47 13  H -44 V -12
WIRE2 0 60 9  0 0  44 12  H 217
WIRE2 255 96 11  0 0  49 14  H -163 V 12
WIRE2 0 108 7  0 0  48 12  H 82
WIRE2 0 12 7  0 0  0 0  H 255
WIRE2 0 36 8  0 0  46 13  H 113
WIRE2 255 84 8  0 0  46 10  H -168 V 12
WIRE2 255 192 12  0 0  44 18  H -119 V 12 V 12 H -82
WIRE2 255 216 10  0 0  45 14  H -105
WIRE2 255 48 9  0 0  46 13  H -254
WIRE2 0 144 11  0 0  44 15  H 50 V -12
WIRE2 255 138 11  0 0  46 16  H -94
```
</details>

---

### Sample 110: manhattan_eval_00073

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00073.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00073_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4012 |
| DICE | 0.5726 |
| BOUNDARY_F1 | 0.3749 |
| SKELETON_F1 | 0.2150 |
| ASSD | 4.9952 |
| HD95 | 25.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 180 8  0 0  47 12  H 245
WIRE2 0 108 12  0 0  47 14  H 75 V -16
WIRE2 0 204 13  0 0  43 15  H 98 V 16 V 16 H 48
WIRE2 255 60 13  0 0  46 18  H -82 V 16
WIRE2 0 236 11  0 0  49 17  H 50 V -16 V -16 H 32
WIRE2 0 12 9  0 0  46 12  H 69 V 16
WIRE2 255 140 8  0 0  45 14  H -85 V -16
WIRE2 0 44 8  0 0  46 14  H 96 V 16
WIRE2 255 124 12  0 0  43 17  H -25 V -16
WIRE2 255 172 13  0 0  0 0  H -255
WIRE2 0 28 10  0 0  49 14  H 61
WIRE2 0 92 11  0 0  49 17  H 75 V -16
WIRE2 255 76 12  0 0  47 17  H -44
WIRE2 0 156 13  0 0  45 17  H 176 V -16
WIRE2 0 220 12  0 0  48 16  H 50
```
</details>

---

### Sample 111: manhattan_eval_00074

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00074.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00074_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4786 |
| DICE | 0.6474 |
| BOUNDARY_F1 | 0.5632 |
| SKELETON_F1 | 0.3182 |
| ASSD | 2.8597 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 12  0 0  46 16  H -207
WIRE2 255 207 8  0 0  48 12  H -253
WIRE2 0 117 11  0 0  0 0  H 255
WIRE2 255 243 11  0 0  47 14  H -54
WIRE2 0 96 8  0 0  46 10  H 78 V -15
WIRE2 0 27 10  0 0  0 0  H 255
WIRE2 0 102 8  0 0  48 12  H 129
WIRE2 0 177 9  0 0  0 0  H 255
WIRE2 255 192 9  0 0  0 0  H -255
WIRE2 255 66 8  0 0  48 12  H -217 V 15 H -38
WIRE2 255 12 7  0 0  49 13  H -119 V 15 V 15 H -119
WIRE2 0 147 7  0 0  49 13  H 207 V 15
WIRE2 0 42 8  0 0  49 14  H 77 V 15
WIRE2 255 132 13  0 0  49 15  H -60
WIRE2 0 57 11  0 0  49 17  H 57
WIRE2 255 162 9  0 0  48 15  H -25 V -15
WIRE2 0 182 8  0 0  48 14  H 72 V -15 H 63
WIRE2 255 72 12  0 0  48 16  H -72
WIRE2 255 87 11  0 0  46 16  H -68
```
</details>

---

### Sample 112: manhattan_eval_00075

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00075.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00075_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6110 |
| DICE | 0.7585 |
| BOUNDARY_F1 | 0.7087 |
| SKELETON_F1 | 0.5752 |
| ASSD | 2.3720 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 180 9  0 0  47 13  H 232 V -16
WIRE2 255 108 10  0 0  0 0  H -255
WIRE2 255 124 10  0 0  43 14  H -128 V 16
WIRE2 255 140 10  0 0  48 15  H -18 V -16
WIRE2 0 76 9  0 0  48 13  H 38 V 16
WIRE2 0 44 11  0 0  49 13  H 130 V -16 V -16 H 103
WIRE2 0 28 12  0 0  47 17  H 95
WIRE2 0 204 11  0 0  46 15  H 106 V 16
WIRE2 0 236 10  0 0  43 14  H 229 V -16 H 16
WIRE2 0 12 8  0 0  44 13  H 25 V 16
WIRE2 0 92 13  0 0  49 17  H 86 V -16 V -16 H 118
WIRE2 255 60 11  0 0  43 16  H -123
WIRE2 0 156 11  0 0  44 14  H 100
WIRE2 255 172 12  0 0  48 16  H -209 V -16
WIRE2 255 220 9  0 0  43 13  H -16 V 16
WIRE2 0 216 13  0 0  46 17  H 64
WIRE2 0 112 10  0 0  44 15  H 42 V 16 V 16 H 52
```
</details>

---

### Sample 113: manhattan_eval_00076

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00076.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00076_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4155 |
| DICE | 0.5870 |
| BOUNDARY_F1 | 0.4145 |
| SKELETON_F1 | 0.3150 |
| ASSD | 4.5058 |
| HD95 | 22.2258 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 11  0 0  0 0  H 255
WIRE2 0 180 10  0 0  44 12  H 63 V -12 V -12 V -12 V -12
WIRE2 255 84 7  0 0  49 11  H -231 V 12
WIRE2 0 24 10  0 0  44 15  H 37 V -12 H 161
WIRE2 0 192 12  0 0  47 15  H 50 V 12 V 12 V 12 H 184
WIRE2 0 204 11  0 0  43 14  H 49 V 12
WIRE2 0 168 10  0 0  45 15  H 25 V -12
WIRE2 0 144 8  0 0  48 13  H 23 V 12
WIRE2 0 228 10  0 0  49 13  H 26 V -12
WIRE2 0 36 12  0 0  48 17  H 40 V -12 V -12 H 12
WIRE2 255 72 12  0 0  47 15  H -79 V -12
WIRE2 0 108 13  0 0  43 15  H 21 V 12
WIRE2 255 120 12  0 0  49 16  H -58 V 12 V 12 V 12 H -57
WIRE2 0 96 13  0 0  44 16  H 18 V -12 V -12 H 14
WIRE2 0 48 13  0 0  48 16  H 97 V -12
```
</details>

---

### Sample 114: manhattan_eval_00077

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00077.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00077_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3703 |
| DICE | 0.5404 |
| BOUNDARY_F1 | 0.4591 |
| SKELETON_F1 | 0.2808 |
| ASSD | 3.2937 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 7  0 0  0 0  H -170 V 16 H -85
WIRE2 255 28 11  0 0  46 13  H -154 V 16
WIRE2 0 220 11  0 0  48 14  H 78 V -16 V -16 H 159
WIRE2 0 108 11  0 0  45 14  H 35 V 16
WIRE2 255 204 8  0 0  45 11  H -30 V -16
WIRE2 255 76 7  0 0  0 0  H -255
WIRE2 255 172 10  0 0  47 14  H -42
WIRE2 255 60 7  0 0  0 0  H -255
WIRE2 0 92 12  0 0  0 0  H 255
WIRE2 255 236 11  0 0  47 15  H -142
WIRE2 0 25 8  0 0  46 11  H 88
WIRE2 255 124 10  0 0  45 13  H -163 V -16
WIRE2 255 188 11  0 0  44 14  H -40
WIRE2 255 44 7  0 0  0 0  H -255
WIRE2 255 12 12  0 0  48 16  H -114
WIRE2 0 140 7  0 0  46 10  H 164 V -16
WIRE2 255 216 11  0 0  43 13  H -31 V -16 V -16 V -16 V -16
WIRE2 255 110 10  0 0  48 13  H -150 V -16
```
</details>

---

### Sample 115: manhattan_eval_00078

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00078.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00078_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5815 |
| DICE | 0.7354 |
| BOUNDARY_F1 | 0.7246 |
| SKELETON_F1 | 0.6800 |
| ASSD | 2.0387 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 144 10  0 0  47 12  H -52 V -12 V -12 V -12 H -128
WIRE2 0 180 11  0 0  47 14  H 75 V 12
WIRE2 0 12 8  0 0  47 10  H 25 V 12
WIRE2 255 228 9  0 0  47 11  H -137 V 12
WIRE2 0 240 12  0 0  46 14  H 38 V -12
WIRE2 0 204 7  0 0  0 0  H 255
WIRE2 0 60 10  0 0  46 14  H 135 V -12 V -12 H 42
WIRE2 255 132 10  0 0  44 13  H -131 V 12
WIRE2 0 108 10  0 0  46 16  H 208 V -12
WIRE2 255 96 7  0 0  47 13  H -95 V 12 H -84
WIRE2 0 24 12  0 0  44 15  H 22 V 12
WIRE2 0 48 8  0 0  48 10  H 229 V 12
WIRE2 0 156 8  0 0  44 12  H 110 V -12 V -12 V -12 V -12 H 126
WIRE2 255 84 8  0 0  49 14  H -194 V -12
WIRE2 255 120 7  0 0  46 11  H -52
WIRE2 255 168 8  0 0  48 10  H -183 V -12
WIRE2 255 192 7  0 0  43 13  H -166
WIRE2 255 12 8  0 0  49 12  H -226 V 12 H -12
WIRE2 255 36 9  0 0  48 11  H -28 V 12
WIRE2 255 72 10  0 0  45 13  H -25 V -12
WIRE2 0 216 9  0 0  43 11  H 34 V 12
```
</details>

---

### Sample 116: manhattan_eval_00079

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00079.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00079_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5236 |
| DICE | 0.6874 |
| BOUNDARY_F1 | 0.3757 |
| SKELETON_F1 | 0.2763 |
| ASSD | 4.4113 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 182 12  0 0  0 0  H -123 V 13 H -132
WIRE2 0 129 9  0 0  48 14  H 54 V 13
WIRE2 255 90 12  0 0  44 17  H -222 V -13
WIRE2 255 208 12  0 0  46 18  H -34 V 13
WIRE2 0 194 13  0 0  47 18  H 122
WIRE2 255 12 13  0 0  48 17  H -84 V 13
WIRE2 0 142 13  0 0  49 16  H 213
WIRE2 0 25 10  0 0  48 15  H 47 V 13
WIRE2 255 233 13  0 0  45 16  H -195 V -13 H -22
WIRE2 255 116 12  0 0  46 15  H -41 V 13 H -169
WIRE2 255 168 9  0 0  43 12  H -202 V 13 H -45
WIRE2 0 103 11  0 0  40 14  H 129 V 13
WIRE2 255 155 10  0 0  44 15  H -34 V 13
WIRE2 255 64 12  0 0  42 17  H -77 V -13
WIRE2 0 38 9  0 0  43 11  H 197 V 13
WIRE2 255 77 12  0 0  46 17  H -88 V -13
WIRE2 255 51 12  0 0  44 16  H -169 V 13
WIRE2 255 220 13  0 0  49 18  H -32
WIRE2 255 110 12  0 0  45 16  H -16 V 13
WIRE2 0 188 13  0 0  45 17  H 104
WIRE2 255 27 12  0 0  46 17  H -79
WIRE2 0 12 8  0 0  49 12  H 10
```
</details>

---

### Sample 117: manhattan_eval_00080

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00080.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00080_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5952 |
| DICE | 0.7463 |
| BOUNDARY_F1 | 0.7422 |
| SKELETON_F1 | 0.7081 |
| ASSD | 2.4108 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 194 8  0 0  0 0  H -143 V 17 H -112
WIRE2 255 131 7  0 0  49 10  H -223
WIRE2 255 216 7  0 0  0 0  H -255
WIRE2 0 233 10  0 0  46 13  H 87
WIRE2 255 97 12  0 0  43 16  H -38
WIRE2 0 165 8  0 0  46 10  H 37 V -17 H 141
WIRE2 255 12 10  0 0  46 15  H -78
WIRE2 255 114 12  0 0  43 18  H -25 V -17
WIRE2 0 29 7  0 0  0 0  H 255
WIRE2 255 181 11  0 0  45 14  H -127 V 17 H -29
WIRE2 0 63 12  0 0  43 15  H 66 V -17
WIRE2 0 80 10  0 0  45 12  H 155
WIRE2 255 46 7  0 0  0 0  H -255
```
</details>

---

### Sample 118: manhattan_eval_00081

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00081.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00081_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3985 |
| DICE | 0.5699 |
| BOUNDARY_F1 | 0.4551 |
| SKELETON_F1 | 0.2559 |
| ASSD | 4.1521 |
| HD95 | 21.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 12  0 0  0 0  H 160 V 15 V 15 V 15 V 15
WIRE2 255 177 11  0 0  45 13  H -87 V 15
WIRE2 0 222 13  0 0  46 18  H 130 V -15 H 19
WIRE2 255 207 10  0 0  48 16  H -38 V -15 H -216
WIRE2 0 12 7  0 0  49 10  H 128 V 15
WIRE2 255 132 8  0 0  46 10  H -32 V -15 V -15 V -15 H -114
WIRE2 0 102 12  0 0  49 17  H 124 V -15 V -15 V -15 H 98
WIRE2 0 87 10  0 0  47 14  H 93
WIRE2 0 27 12  0 0  45 17  H 163 V -15
WIRE2 0 147 12  0 0  46 16  H 27 V 15 V 15 H 13
WIRE2 255 162 7  0 0  48 11  H -12
WIRE2 0 237 13  0 0  49 17  H 130 V -15 H 13
WIRE2 255 72 11  0 0  44 17  H -27
WIRE2 255 42 12  0 0  43 15  H -25 V 15 V 15 V 15 V 15
WIRE2 255 192 8  0 0  44 13  H -68
WIRE2 0 195 11  0 0  49 15  H 120
WIRE2 0 57 10  0 0  43 14  H 252
```
</details>

---

### Sample 119: manhattan_eval_00082

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00082.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00082_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4394 |
| DICE | 0.6105 |
| BOUNDARY_F1 | 0.4002 |
| SKELETON_F1 | 0.2759 |
| ASSD | 4.1416 |
| HD95 | 20.2668 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 7  0 0  46 11  H -29 V 15
WIRE2 255 12 8  0 0  46 12  H -173 V 15
WIRE2 255 147 10  0 0  44 14  H -25 V 15
WIRE2 0 182 10  0 0  45 14  H 231 V -15 V -15 H 19
WIRE2 255 102 9  0 0  48 13  H -55 V -15
WIRE2 0 57 11  0 0  49 14  H 100 V -15
WIRE2 0 27 11  0 0  47 16  H 66 V 15
WIRE2 0 237 12  0 0  47 16  H 49 V -15 H 101
WIRE2 255 192 10  0 0  44 16  H -25 V 15 V 15
WIRE2 255 162 11  0 0  43 14  H -20
WIRE2 0 42 7  0 0  48 11  H 102
WIRE2 255 72 8  0 0  43 12  H -25 V 15 H -10
WIRE2 0 127 8  0 0  46 12  H 58 V 15
WIRE2 255 177 13  0 0  43 15  H -190
WIRE2 255 207 13  0 0  46 18  H -71 V 15
WIRE2 255 132 11  0 0  45 14  H -144 V 15
```
</details>

---

### Sample 120: manhattan_eval_00083

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00083.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00083_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5035 |
| DICE | 0.6698 |
| BOUNDARY_F1 | 0.4821 |
| SKELETON_F1 | 0.2564 |
| ASSD | 3.0203 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 168 8  0 0  0 0  H -190 V -14 H -65
WIRE2 255 208 7  0 0  48 11  H -31 V 14
WIRE2 255 222 12  0 0  46 17  H -62 V -14
WIRE2 255 152 10  0 0  0 0  H -255
WIRE2 255 68 12  0 0  47 15  H -221 V 14
WIRE2 0 138 11  0 0  49 14  H 193 V -14 H 42
WIRE2 255 12 12  0 0  46 15  H -149 V 14 H -20
WIRE2 255 26 12  0 0  45 16  H -118
WIRE2 255 54 11  0 0  48 17  H -25 V 14 V 14 V 14 V 14
WIRE2 255 180 11  0 0  47 17  H -200 V -14
WIRE2 255 110 10  0 0  49 14  H -28 V -14
WIRE2 0 124 11  0 0  48 16  H 159 V -14
WIRE2 0 236 8  0 0  46 10  H 169 V -14
WIRE2 0 194 12  0 0  48 15  H 216 V 14
WIRE2 0 12 10  0 0  44 13  H 100 V 14 H 10
WIRE2 0 96 8  0 0  45 11  H 109 V 14
WIRE2 0 82 7  0 0  44 13  H 54
WIRE2 255 40 11  0 0  45 16  H -70 V -14 H -20
WIRE2 0 106 10  0 0  47 15  H 109 V 14
WIRE2 0 28 7  0 0  44 11  H 65
```
</details>

---

### Sample 121: manhattan_eval_00084

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00084.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00084_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5699 |
| DICE | 0.7260 |
| BOUNDARY_F1 | 0.4976 |
| SKELETON_F1 | 0.2603 |
| ASSD | 4.2034 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 228 7  0 0  42 11  H -46 V -12 V -12 H -16
WIRE2 255 36 8  0 0  47 14  H -232
WIRE2 255 156 9  0 0  48 12  H -221 V 12 V 12 H -31
WIRE2 0 132 11  0 0  44 15  H 227 V -12
WIRE2 255 168 10  0 0  44 15  H -35 V -12 V -12 H -112
WIRE2 0 180 9  0 0  44 14  H 118 V -12
WIRE2 0 144 10  0 0  47 14  H 226 V -12
WIRE2 0 120 11  0 0  46 17  H 111
WIRE2 255 204 11  0 0  48 15  H -58
WIRE2 0 96 13  0 0  0 0  H 255
WIRE2 0 60 9  0 0  43 12  H 223 V 12
WIRE2 255 216 10  0 0  44 16  H -43
WIRE2 255 12 7  0 0  42 10  H -33 V 12
WIRE2 0 192 12  0 0  0 0  H 255
WIRE2 0 72 7  0 0  47 11  H 224
WIRE2 255 84 13  0 0  45 15  H -255
WIRE2 0 24 9  0 0  47 14  H 162 V 12
WIRE2 0 48 9  0 0  43 14  H 221 V 12
WIRE2 255 240 7  0 0  48 11  H -45 V -12
WIRE2 255 108 13  0 0  45 15  H -37
```
</details>

---

### Sample 122: manhattan_eval_00085

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00085.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00085_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5609 |
| DICE | 0.7187 |
| BOUNDARY_F1 | 0.7026 |
| SKELETON_F1 | 0.5844 |
| ASSD | 2.4793 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 240 9  0 0  45 11  H -223 V -12
WIRE2 255 120 10  0 0  47 14  H -189 V -12
WIRE2 255 156 10  0 0  45 15  H -144 V 12
WIRE2 255 216 10  0 0  48 14  H -152 V -12
WIRE2 0 204 7  0 0  45 11  H 25 V 12
WIRE2 0 12 13  0 0  44 16  H 191 V 12
WIRE2 255 24 9  0 0  43 12  H -159
WIRE2 0 60 9  0 0  43 14  H 63 V -12
WIRE2 255 96 8  0 0  46 11  H -231
WIRE2 255 132 7  0 0  45 13  H -159
WIRE2 255 84 9  0 0  45 12  H -138 V -12 H -112
WIRE2 255 36 7  0 0  44 11  H -104 V 12
WIRE2 0 168 9  0 0  48 14  H 28 V 12 V 12 V 12 V 12
WIRE2 0 48 7  0 0  48 10  H 33 V 12
WIRE2 255 180 12  0 0  43 16  H -181 V 12 V 12 H -43
WIRE2 0 72 8  0 0  43 11  H 58 V -12
WIRE2 0 144 11  0 0  43 15  H 33 V 12 H 125
WIRE2 255 108 8  0 0  49 10  H -174
WIRE2 0 228 8  0 0  47 14  H 18
WIRE2 255 192 12  0 0  45 16  H -158 V 12 V 12 H -37
```
</details>

---

### Sample 123: manhattan_eval_00086

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00086.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00086_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6851 |
| DICE | 0.8131 |
| BOUNDARY_F1 | 0.6373 |
| SKELETON_F1 | 0.4561 |
| ASSD | 3.3359 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 120 13  0 0  0 0  H -255
WIRE2 255 156 12  0 0  0 0  H -255
WIRE2 255 240 10  0 0  0 0  H -255
WIRE2 255 204 7  0 0  0 0  H -255
WIRE2 255 228 12  0 0  46 14  H -62 V -12
WIRE2 255 72 12  0 0  49 17  H -144 V -12 V -12 V -12 V -12 H -109
WIRE2 255 180 11  0 0  48 13  H -139 V 12
WIRE2 255 192 7  0 0  49 12  H -67
WIRE2 255 168 11  0 0  44 16  H -215
WIRE2 255 24 12  0 0  49 16  H -207
WIRE2 0 216 13  0 0  44 18  H 121 V -12
WIRE2 0 12 8  0 0  46 13  H 186
WIRE2 255 108 10  0 0  47 14  H -88 V 12
WIRE2 255 48 9  0 0  47 12  H -97 V 12
WIRE2 255 96 9  0 0  44 13  H -72 V -12
WIRE2 255 60 13  0 0  46 18  H -129
WIRE2 255 36 8  0 0  49 12  H -93 V 12
WIRE2 255 84 7  0 0  49 13  H -43
WIRE2 255 144 12  0 0  44 18  H -49 V 12 H -12
WIRE2 255 132 10  0 0  45 14  H -211 V 12
```
</details>

---

### Sample 124: manhattan_eval_00087

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00087.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00087_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6756 |
| DICE | 0.8064 |
| BOUNDARY_F1 | 0.7530 |
| SKELETON_F1 | 0.7174 |
| ASSD | 2.0219 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 177 11  0 0  0 0  H -209 V -15 V -15 H -46
WIRE2 0 132 9  0 0  43 13  H 48 V -15 V -15 V -15 V -15
WIRE2 255 162 11  0 0  47 15  H -64 V 15
WIRE2 255 102 13  0 0  44 17  H -119
WIRE2 0 42 10  0 0  0 0  H 255
WIRE2 0 237 11  0 0  45 14  H 27 V -15 V -15 H 201
WIRE2 0 27 9  0 0  49 14  H 163 V 15
WIRE2 255 207 12  0 0  0 0  H -255
WIRE2 255 117 12  0 0  44 17  H -224 V -15 V -15 H -28
WIRE2 0 12 9  0 0  49 11  H 162 V 15
WIRE2 255 147 13  0 0  46 17  H -34 V -15 V -15 H -191
WIRE2 255 192 9  0 0  46 11  H -133 V 15
WIRE2 255 222 9  0 0  47 11  H -114 V -15
WIRE2 255 24 11  0 0  45 15  H -29 V -15
WIRE2 0 72 7  0 0  45 13  H 25 V 15 V 15 V 15 V 15
WIRE2 255 57 12  0 0  47 15  H -137 V 15 V 15 H -13
```
</details>

---

### Sample 125: manhattan_eval_00088

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00088.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00088_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4431 |
| DICE | 0.6141 |
| BOUNDARY_F1 | 0.5092 |
| SKELETON_F1 | 0.3683 |
| ASSD | 3.5559 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 9  0 0  48 12  H -228 V 17 V 17 V 17 H -24
WIRE2 255 133 8  0 0  49 13  H -167 V 17 V 17 V 17 V 17
WIRE2 255 12 10  0 0  47 13  H -224 V 17 V 17 V 17 V 17
WIRE2 0 216 11  0 0  48 14  H 94
WIRE2 255 97 11  0 0  43 17  H -175
WIRE2 255 114 12  0 0  49 17  H -109 V 17
WIRE2 0 63 13  0 0  45 17  H 73 V -17
WIRE2 0 182 9  0 0  46 11  H 149 V 17 V 17 H 84
WIRE2 0 46 7  0 0  43 12  H 39 V -17
WIRE2 0 80 9  0 0  47 13  H 161 V -17 H 75
WIRE2 255 233 12  0 0  45 16  H -164 V -17 H -87
WIRE2 0 29 7  0 0  45 10  H 59 V -17
WIRE2 255 203 10  0 0  45 16  H -48
WIRE2 255 199 11  0 0  43 17  H -50 V 17
WIRE2 255 169 9  0 0  45 12  H -51 V 17
```
</details>

---

### Sample 126: manhattan_eval_00089

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00089.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00089_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6834 |
| DICE | 0.8119 |
| BOUNDARY_F1 | 0.8017 |
| SKELETON_F1 | 0.7861 |
| ASSD | 1.6078 |
| HD95 | 8.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 13  0 0  0 0  H 155
WIRE2 255 236 9  0 0  0 0  H -255
WIRE2 0 60 7  0 0  49 11  H 106
WIRE2 0 220 10  0 0  45 14  H 79 V -16 H 175
WIRE2 0 12 9  0 0  0 0  H 255
WIRE2 255 28 9  0 0  45 13  H -101 V 16 V 16 V 16 H -94
WIRE2 0 44 11  0 0  43 14  H 58 V -16
WIRE2 0 156 8  0 0  43 12  H 228 V -16
WIRE2 255 188 13  0 0  0 0  H -255
WIRE2 0 204 11  0 0  44 17  H 29 V 16
WIRE2 0 92 7  0 0  0 0  H 255
WIRE2 0 172 8  0 0  43 12  H 186
WIRE2 255 140 7  0 0  45 12  H -172 V -16
WIRE2 255 76 8  0 0  49 13  H -51 V 16
WIRE2 0 108 12  0 0  44 18  H 55
WIRE2 0 132 13  0 0  47 19  H 54 V -16
```
</details>

---

### Sample 127: manhattan_eval_00090

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00090.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00090_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6776 |
| DICE | 0.8078 |
| BOUNDARY_F1 | 0.8029 |
| SKELETON_F1 | 0.7843 |
| ASSD | 1.7726 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 13  0 0  0 0  H -255
WIRE2 0 236 10  0 0  45 12  H 212 V -16 V -16 V -16 V -16
WIRE2 255 204 8  0 0  49 14  H -252
WIRE2 0 60 9  0 0  43 13  H 170 V 16
WIRE2 255 124 8  0 0  49 13  H -57
WIRE2 0 188 11  0 0  43 14  H 110 V -16
WIRE2 0 92 9  0 0  43 13  H 82 V -16
WIRE2 0 12 10  0 0  45 13  H 48 V 16 V 16 H 22
WIRE2 255 108 10  0 0  43 14  H -172 V 16 H -57
WIRE2 255 140 11  0 0  47 16  H -62 V -16 H -20
WIRE2 0 220 10  0 0  46 14  H 91 V -16 V -16 H 163
WIRE2 0 76 13  0 0  46 18  H 44 V 16
WIRE2 255 44 9  0 0  47 12  H -152
WIRE2 255 28 11  0 0  46 14  H -152
WIRE2 255 216 7  0 0  49 11  H -67
WIRE2 0 172 11  0 0  43 16  H 122 V 16
```
</details>

---

### Sample 128: manhattan_eval_00091

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00091.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00091_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6545 |
| DICE | 0.7912 |
| BOUNDARY_F1 | 0.6648 |
| SKELETON_F1 | 0.5666 |
| ASSD | 2.4217 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 148 10  0 0  47 12  H -230
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 255 194 13  0 0  0 0  H -255
WIRE2 255 180 12  0 0  0 0  H -255
WIRE2 0 60 13  0 0  46 17  H 194 V 16
WIRE2 0 76 11  0 0  45 17  H 102
WIRE2 0 44 8  0 0  47 12  H 139 V -16
WIRE2 0 236 11  0 0  0 0  H 255
WIRE2 255 220 11  0 0  46 17  H -96 V -16
WIRE2 0 28 8  0 0  48 12  H 112
WIRE2 255 156 11  0 0  49 17  H -50
WIRE2 255 124 8  0 0  47 13  H -119
WIRE2 0 108 12  0 0  49 17  H 130 V 16
WIRE2 0 92 8  0 0  45 10  H 243
WIRE2 255 172 12  0 0  0 0  H -255
WIRE2 255 206 11  0 0  47 14  H -67 V 16
```
</details>

---

### Sample 129: manhattan_eval_00092

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00092.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00092_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5739 |
| DICE | 0.7292 |
| BOUNDARY_F1 | 0.7177 |
| SKELETON_F1 | 0.6911 |
| ASSD | 2.3883 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 156 10  0 0  0 0  H 255
WIRE2 255 12 7  0 0  46 10  H -254
WIRE2 255 220 12  0 0  0 0  H -255
WIRE2 0 108 11  0 0  47 15  H 71 V 16
WIRE2 0 172 12  0 0  45 14  H 160 V 16
WIRE2 255 188 10  0 0  45 14  H -44
WIRE2 255 140 9  0 0  48 13  H -165 V -16
WIRE2 0 204 13  0 0  0 0  H 255
WIRE2 255 124 11  0 0  49 15  H -106
WIRE2 0 236 7  0 0  43 13  H 54 V -16
WIRE2 0 12 7  0 0  47 10  H 54 V 16
WIRE2 0 92 7  0 0  0 0  H 255
WIRE2 0 28 11  0 0  45 15  H 48 V 16
WIRE2 0 60 10  0 0  45 14  H 135 V -16
WIRE2 0 148 8  0 0  46 13  H 41
WIRE2 255 76 10  0 0  46 13  H -118
```
</details>

---

### Sample 130: manhattan_eval_00093

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00093.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00093_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6341 |
| DICE | 0.7761 |
| BOUNDARY_F1 | 0.4122 |
| SKELETON_F1 | 0.3232 |
| ASSD | 4.3976 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 28 7  0 0  0 0  H 255
WIRE2 255 132 10  0 0  0 0  H -255
WIRE2 0 208 8  0 0  0 0  H 53 V 12 H 202
WIRE2 0 196 10  0 0  43 12  H 111 V 12
WIRE2 255 236 9  0 0  49 13  H -178
WIRE2 255 220 8  0 0  44 12  H -108
WIRE2 255 212 8  0 0  47 11  H -164
WIRE2 255 144 12  0 0  0 0  H -255
WIRE2 0 164 8  0 0  48 11  H 155 V 12
WIRE2 255 156 7  0 0  47 13  H -77 V -12
WIRE2 0 188 11  0 0  47 15  H 119 V 12
WIRE2 255 12 10  0 0  46 14  H -60
WIRE2 255 92 11  0 0  43 15  H -234 V 12 V 12 V 12 H -19
WIRE2 255 60 7  0 0  44 11  H -98 V -12
WIRE2 255 108 12  0 0  46 15  H -179
WIRE2 0 76 9  0 0  47 11  H 217 V -12 H 11
WIRE2 255 124 11  0 0  45 17  H -205
WIRE2 255 244 7  0 0  43 10  H -27 V 12
WIRE2 0 36 12  0 0  0 0  H 255
WIRE2 0 48 9  0 0  47 13  H 64 V -12
WIRE2 255 116 9  0 0  40 11  H -126
WIRE2 255 84 13  0 0  48 16  H -158
```
</details>

---

### Sample 131: manhattan_eval_00094

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00094.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00094_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6835 |
| DICE | 0.8120 |
| BOUNDARY_F1 | 0.7861 |
| SKELETON_F1 | 0.7787 |
| ASSD | 1.9793 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 156 12  0 0  48 16  H 233 V 16
WIRE2 255 28 13  0 0  47 18  H -68 V 16 H -109
WIRE2 255 220 7  0 0  45 11  H -137 V 16
WIRE2 255 60 9  0 0  43 15  H -132
WIRE2 0 204 11  0 0  46 15  H 61
WIRE2 0 188 7  0 0  44 11  H 91 V 16
WIRE2 0 124 13  0 0  48 16  H 225 V -16 V -16 V -16 V -16 H 29
WIRE2 0 44 12  0 0  47 17  H 81
WIRE2 255 236 13  0 0  43 17  H -56
WIRE2 0 140 10  0 0  0 0  H 255
WIRE2 0 92 8  0 0  44 12  H 208
WIRE2 255 12 11  0 0  49 17  H -126 V 16
WIRE2 0 76 9  0 0  0 0  H 255
WIRE2 255 108 13  0 0  48 19  H -18 V -16
```
</details>

---

### Sample 132: manhattan_eval_00095

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00095.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00095_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4596 |
| DICE | 0.6298 |
| BOUNDARY_F1 | 0.4179 |
| SKELETON_F1 | 0.2269 |
| ASSD | 3.7980 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 117 7  0 0  0 0  H -32 V -15 H -223
WIRE2 255 147 12  0 0  0 0  H -255
WIRE2 255 12 12  0 0  45 14  H -51 V 15
WIRE2 0 72 12  0 0  44 15  H 44 V 15
WIRE2 255 132 12  0 0  48 17  H -117 V -15
WIRE2 0 192 8  0 0  46 11  H 165 V -15
WIRE2 0 87 13  0 0  47 19  H 25 V 15
WIRE2 255 222 12  0 0  48 17  H -83 V -15
WIRE2 0 27 9  0 0  45 12  H 124 V -15
WIRE2 0 207 9  0 0  45 13  H 237
WIRE2 255 162 13  0 0  46 18  H -171 V 15
WIRE2 0 177 10  0 0  46 15  H 45 V -15
WIRE2 255 42 8  0 0  45 10  H -183 V 15
WIRE2 255 57 7  0 0  45 11  H -124
WIRE2 0 102 11  0 0  45 15  H 22 V 15
WIRE2 0 12 7  0 0  44 10  H 115 V 15 V 15 H 139
WIRE2 0 237 10  0 0  43 14  H 90 V -15
WIRE2 255 177 13  0 0  44 17  H -17 V -15 V -15 H -111
WIRE2 255 102 7  0 0  44 10  H -32 V -15 V -15 V -15 V -15 H -61
WIRE2 0 62 8  0 0  45 10  H 30 V -15
WIRE2 255 212 8  0 0  46 11  H -14
```
</details>

---

### Sample 133: manhattan_eval_00096

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00096.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00096_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5624 |
| DICE | 0.7199 |
| BOUNDARY_F1 | 0.6976 |
| SKELETON_F1 | 0.7022 |
| ASSD | 2.5771 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 207 7  0 0  48 11  H 142 V 15
WIRE2 0 222 9  0 0  48 14  H 61 V 15 H 13
WIRE2 255 102 9  0 0  46 12  H -188
WIRE2 0 117 8  0 0  47 11  H 116 V 15
WIRE2 255 237 9  0 0  49 11  H -68 V 15
WIRE2 0 177 10  0 0  0 0  H 255
WIRE2 0 72 10  0 0  47 15  H 57 V -15
WIRE2 0 87 11  0 0  0 0  H 255
WIRE2 0 132 8  0 0  48 12  H 42
WIRE2 0 147 8  0 0  43 11  H 55
WIRE2 255 12 9  0 0  44 13  H -96 V 15 H -155
WIRE2 255 192 12  0 0  45 16  H -42 V -15 V -15 H -213
WIRE2 0 57 8  0 0  43 12  H 56
WIRE2 0 42 7  0 0  45 12  H 44 V 15
WIRE2 255 162 11  0 0  48 15  H -48
WIRE2 255 168 11  0 0  43 17  H -25 V -15 V -15 V -15 V -15
WIRE2 255 27 7  0 0  44 10  H -153
WIRE2 0 24 7  0 0  45 12  H 50 V 15
```
</details>

---

### Sample 134: manhattan_eval_00097

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00097.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00097_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5753 |
| DICE | 0.7304 |
| BOUNDARY_F1 | 0.3704 |
| SKELETON_F1 | 0.2633 |
| ASSD | 4.3420 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 28 7  0 0  0 0  H -255
WIRE2 255 188 10  0 0  0 0  H -255
WIRE2 255 220 13  0 0  49 17  H -113 V -12 V -12 V -12 V -12
WIRE2 255 204 8  0 0  44 13  H -102
WIRE2 255 140 7  0 0  0 0  H -255
WIRE2 0 236 9  0 0  43 11  H 60 V -12 H 64
WIRE2 255 108 9  0 0  47 13  H -65
WIRE2 0 76 12  0 0  48 17  H 78 V -12
WIRE2 0 12 12  0 0  46 15  H 36 V 12
WIRE2 0 156 11  0 0  44 15  H 243
WIRE2 0 212 8  0 0  45 13  H 28 V -12
WIRE2 255 124 8  0 0  45 10  H -225 V -12
WIRE2 0 172 11  0 0  43 16  H 218
WIRE2 255 92 12  0 0  48 16  H -157
WIRE2 255 164 10  0 0  45 12  H -218 V 12
WIRE2 255 60 12  0 0  47 17  H -255
WIRE2 255 36 7  0 0  0 0  H -255
WIRE2 0 196 13  0 0  47 17  H 127
WIRE2 0 228 8  0 0  43 13  H 27 V -12
WIRE2 255 116 8  0 0  43 12  H -210
WIRE2 0 44 13  0 0  45 17  H 107 V 12 V 12 V 12 V 12 H 112
WIRE2 255 132 7  0 0  49 10  H -132 V -12
WIRE2 255 88 13  0 0  44 17  H -175
```
</details>

---

### Sample 135: manhattan_eval_00098

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00098.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00098_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4365 |
| DICE | 0.6077 |
| BOUNDARY_F1 | 0.6009 |
| SKELETON_F1 | 0.4361 |
| ASSD | 2.8100 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 8  0 0  0 0  H -255
WIRE2 0 180 13  0 0  48 17  H 144
WIRE2 255 216 12  0 0  48 14  H -25 V 12 V 12 V 12
WIRE2 0 12 9  0 0  0 0  H 255
WIRE2 0 24 8  0 0  43 13  H 35
WIRE2 255 240 10  0 0  44 13  H -56 V -12 V -12 H -167
WIRE2 0 108 9  0 0  0 0  H 255
WIRE2 255 96 7  0 0  45 12  H -145 V 12 V 12 V 12 V 12 H -38
WIRE2 255 132 12  0 0  45 17  H -49
WIRE2 0 60 7  0 0  44 11  H 165
WIRE2 255 72 8  0 0  47 11  H -25
WIRE2 0 228 13  0 0  43 17  H 51 V -12
WIRE2 0 168 10  0 0  45 13  H 25 V 12
WIRE2 255 120 7  0 0  45 12  H -133
WIRE2 255 156 7  0 0  47 10  H -159 V -12
WIRE2 255 144 8  0 0  46 13  H -64
WIRE2 0 192 12  0 0  44 18  H 14
WIRE2 0 138 8  0 0  48 13  H 43 V 12
WIRE2 255 36 7  0 0  0 0  H -255
WIRE2 255 24 8  0 0  44 10  H -203
WIRE2 0 84 8  0 0  47 13  H 232
```
</details>

---

### Sample 136: manhattan_eval_00099

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00099.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00099_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4423 |
| DICE | 0.6134 |
| BOUNDARY_F1 | 0.5065 |
| SKELETON_F1 | 0.2848 |
| ASSD | 2.9758 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 0 216 8  0 0  0 0  H 255
WIRE2 255 72 7  0 0  0 0  H -255
WIRE2 255 156 7  0 0  0 0  H -255
WIRE2 0 180 8  0 0  0 0  H 255
WIRE2 255 144 7  0 0  43 12  H -228 V 12
WIRE2 0 24 10  0 0  45 14  H 28 V -12
WIRE2 255 48 11  0 0  0 0  H -227 V -12 H -28
WIRE2 255 228 10  0 0  43 12  H -172 V -12 V -12 H -17
WIRE2 255 204 12  0 0  49 16  H -108
WIRE2 0 96 11  0 0  46 16  H 162
WIRE2 255 60 13  0 0  49 17  H -172 V -12
WIRE2 255 132 11  0 0  0 0  H -255
WIRE2 255 168 12  0 0  44 17  H -166
WIRE2 0 108 9  0 0  44 13  H 200
```
</details>

---

### Sample 137: manhattan_eval_00100

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00100.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00100_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4831 |
| DICE | 0.6515 |
| BOUNDARY_F1 | 0.5298 |
| SKELETON_F1 | 0.3735 |
| ASSD | 3.3006 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 76 10  0 0  44 13  H 234
WIRE2 0 108 10  0 0  47 13  H 102
WIRE2 255 204 12  0 0  45 17  H -136 V -16
WIRE2 0 92 8  0 0  47 13  H 150 V 16 V 16 H 29
WIRE2 255 156 10  0 0  49 14  H -85
WIRE2 0 28 8  0 0  49 13  H 106
WIRE2 255 12 10  0 0  46 14  H -225 V 16 H -29
WIRE2 255 140 9  0 0  43 14  H -79
WIRE2 0 44 10  0 0  46 14  H 66
WIRE2 255 236 11  0 0  48 16  H -73
WIRE2 0 60 10  0 0  46 14  H 66 V -16 V -16 H 44
WIRE2 255 188 11  0 0  48 15  H -73 V -16
WIRE2 255 124 9  0 0  47 15  H -76
WIRE2 255 172 8  0 0  44 11  H -69
WIRE2 0 164 11  0 0  49 14  H 175
WIRE2 255 220 11  0 0  45 16  H -97 V 16
```
</details>

---

### Sample 138: manhattan_eval_00101

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00101.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00101_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5479 |
| DICE | 0.7079 |
| BOUNDARY_F1 | 0.6639 |
| SKELETON_F1 | 0.6108 |
| ASSD | 2.5992 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 220 10  0 0  0 0  H 255
WIRE2 255 126 8  0 0  47 12  H -48 V 14
WIRE2 0 208 10  0 0  48 14  H 84 V -14
WIRE2 0 68 12  0 0  46 14  H 177 V -14 V -14 V -14
WIRE2 255 236 10  0 0  49 14  H -115 V -14 H -139
WIRE2 0 110 13  0 0  46 16  H 211 V 14
WIRE2 255 96 9  0 0  49 15  H -46
WIRE2 255 12 13  0 0  44 19  H -32 V 14
WIRE2 255 40 11  0 0  47 14  H -62 V -14
WIRE2 255 54 12  0 0  44 17  H -37
WIRE2 255 180 12  0 0  0 0  H -255
WIRE2 255 152 11  0 0  0 0  H -255
WIRE2 0 166 9  0 0  45 11  H 154 V -14 V -14 V -14 H 45
WIRE2 0 194 12  0 0  49 17  H 20
WIRE2 255 82 8  0 0  49 14  H -46 V 14
WIRE2 0 138 8  0 0  45 10  H 121
WIRE2 0 182 8  0 0  45 10  H 38 V 14
```
</details>

---

### Sample 139: manhattan_eval_00102

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00102.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00102_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3963 |
| DICE | 0.5677 |
| BOUNDARY_F1 | 0.4714 |
| SKELETON_F1 | 0.2597 |
| ASSD | 3.3881 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 240 13  0 0  0 0  H 181
WIRE2 255 202 12  0 0  0 0  H -255
WIRE2 255 12 11  0 0  47 14  H -82
WIRE2 255 183 8  0 0  49 10  H -132 V 19
WIRE2 255 164 9  0 0  44 11  H -199 V 19
WIRE2 255 145 12  0 0  48 18  H -216 V -19
WIRE2 255 126 11  0 0  46 14  H -155 V -19 V -19 V -19 V -19
WIRE2 0 221 12  0 0  0 0  H 255
WIRE2 255 50 10  0 0  49 12  H -208
WIRE2 0 31 9  0 0  43 12  H 27 V -19
WIRE2 0 69 8  0 0  45 13  H 91
WIRE2 0 22 9  0 0  48 14  H 15 V -19
WIRE2 255 107 8  0 0  47 10  H -160 V -19
WIRE2 0 96 7  0 0  43 11  H 50 V 19
```
</details>

---

### Sample 140: manhattan_eval_00103

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00103.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00103_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6352 |
| DICE | 0.7769 |
| BOUNDARY_F1 | 0.7461 |
| SKELETON_F1 | 0.6898 |
| ASSD | 2.3574 |
| HD95 | 14.1421 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 103 8  0 0  43 13  H 226
WIRE2 255 207 11  0 0  0 0  H -255
WIRE2 255 168 8  0 0  0 0  H -255
WIRE2 255 180 7  0 0  48 12  H -194 V 13
WIRE2 255 194 10  0 0  47 13  H -190 V -13
WIRE2 0 129 9  0 0  47 14  H 108 V 13
WIRE2 0 116 10  0 0  44 14  H 154
WIRE2 255 25 12  0 0  43 15  H -75 V -13 H -59
WIRE2 255 155 11  0 0  46 17  H -43 V 13
WIRE2 0 220 10  0 0  48 13  H 30 V -13
WIRE2 255 142 9  0 0  49 13  H -45
WIRE2 0 77 9  0 0  47 12  H 96 V -13
WIRE2 0 64 13  0 0  47 16  H 57 V -13 V -13 H 171
WIRE2 0 38 8  0 0  44 11  H 209 V 13 H 19
WIRE2 0 51 9  0 0  48 11  H 48
WIRE2 0 233 8  0 0  43 12  H 36 V -13
WIRE2 255 12 7  0 0  48 11  H -69 V 13 V 13 H -17
WIRE2 255 90 11  0 0  47 15  H -61
```
</details>

---

### Sample 141: manhattan_eval_00104

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00104.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00104_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4927 |
| DICE | 0.6602 |
| BOUNDARY_F1 | 0.5118 |
| SKELETON_F1 | 0.4070 |
| ASSD | 3.3689 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 114 13  0 0  0 0  H -255
WIRE2 0 240 11  0 0  49 14  H 253
WIRE2 255 142 10  0 0  48 13  H -224 V 17 V 17 V 17 V 17
WIRE2 255 12 7  0 0  43 11  H -185 V 17
WIRE2 255 63 12  0 0  47 18  H -224 V 17
WIRE2 0 165 7  0 0  49 13  H 30 V 17
WIRE2 0 216 12  0 0  46 17  H 177
WIRE2 255 97 11  0 0  45 14  H -56 V -17
WIRE2 0 199 13  0 0  48 15  H 85
WIRE2 0 46 7  0 0  48 10  H 43 V 17 V 17 V 17 V 17 H 159
WIRE2 255 80 12  0 0  47 17  H -26 V -17 V -17 H -21
WIRE2 0 182 10  0 0  47 13  H 14
WIRE2 255 131 9  0 0  45 13  H -83 V 17
WIRE2 0 33 11  0 0  48 15  H 182 V 17 V 17 V 17 V 17
```
</details>

---

### Sample 142: manhattan_eval_00105

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00105.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00105_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5797 |
| DICE | 0.7339 |
| BOUNDARY_F1 | 0.5139 |
| SKELETON_F1 | 0.2826 |
| ASSD | 3.8038 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 180 11  0 0  46 13  H 192 V 12 V 12 H 60
WIRE2 0 120 7  0 0  49 11  H 139 V -12
WIRE2 0 108 13  0 0  43 18  H 202
WIRE2 0 228 11  0 0  45 13  H 91 V -12
WIRE2 0 192 11  0 0  0 0  H 255
WIRE2 0 168 11  0 0  45 16  H 177 V -12
WIRE2 0 24 9  0 0  46 14  H 135
WIRE2 0 48 10  0 0  46 12  H 177 V -12
WIRE2 0 216 7  0 0  47 10  H 100
WIRE2 0 96 12  0 0  0 0  H 255
WIRE2 0 12 7  0 0  0 0  H 255
WIRE2 0 60 9  0 0  48 15  H 91
WIRE2 0 72 9  0 0  47 12  H 91
WIRE2 0 132 8  0 0  44 12  H 64
WIRE2 0 84 9  0 0  49 11  H 61 V 12 V 12 V 12 V 12 H 17
WIRE2 255 156 9  0 0  46 14  H -43
WIRE2 255 204 13  0 0  43 17  H -143 V 12
WIRE2 255 36 11  0 0  43 13  H -74 V -12
```
</details>

---

### Sample 143: manhattan_eval_00106

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00106.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00106_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4636 |
| DICE | 0.6335 |
| BOUNDARY_F1 | 0.4719 |
| SKELETON_F1 | 0.3776 |
| ASSD | 3.9931 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 116 7  0 0  0 0  H 255
WIRE2 255 180 10  0 0  44 13  H -155
WIRE2 255 204 9  0 0  45 11  H -57
WIRE2 0 54 11  0 0  44 17  H 127
WIRE2 255 228 13  0 0  45 18  H -118
WIRE2 255 156 7  0 0  0 0  H -255
WIRE2 255 92 8  0 0  0 0  H -255
WIRE2 0 36 7  0 0  49 11  H 198
WIRE2 255 140 7  0 0  0 0  H -255
WIRE2 0 68 7  0 0  46 11  H 136 V -12 H 30
WIRE2 255 124 9  0 0  46 14  H -36 V -12 V -12 H -27
WIRE2 255 12 12  0 0  43 15  H -43 V 12
WIRE2 0 28 12  0 0  49 16  H 140
WIRE2 255 100 8  0 0  46 10  H -141
WIRE2 255 164 8  0 0  44 10  H -79 V 12
WIRE2 255 44 8  0 0  43 12  H -68
WIRE2 255 216 11  0 0  44 14  H -103 V -12
WIRE2 255 192 8  0 0  43 14  H -62
WIRE2 255 88 8  0 0  44 14  H -153
```
</details>

---

### Sample 144: manhattan_eval_00107

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00107.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00107_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3593 |
| DICE | 0.5287 |
| BOUNDARY_F1 | 0.4289 |
| SKELETON_F1 | 0.2505 |
| ASSD | 3.9067 |
| HD95 | 15.2660 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 162 10  0 0  47 14  H 222 V 18
WIRE2 0 204 8  0 0  48 13  H 51 V 18
WIRE2 0 222 12  0 0  49 14  H 247
WIRE2 255 42 12  0 0  48 15  H -192 V -18
WIRE2 255 24 12  0 0  49 16  H -105 V -18
WIRE2 255 12 12  0 0  44 17  H -209 V 18
WIRE2 0 84 11  0 0  44 15  H 58
WIRE2 255 114 13  0 0  47 16  H -55 V -18 H -102
WIRE2 0 102 9  0 0  45 13  H 46
WIRE2 0 138 10  0 0  43 16  H 25 V -18
WIRE2 255 216 13  0 0  48 16  H -159 V -18
WIRE2 255 144 13  0 0  47 16  H -201 V 18
WIRE2 255 60 9  0 0  0 0  H -255
WIRE2 0 192 8  0 0  45 13  H 49
WIRE2 255 174 9  0 0  49 13  H -20 V 18 V 18 V 18 V 18
```
</details>

---

### Sample 145: manhattan_eval_00108

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00108.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00108_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4924 |
| DICE | 0.6599 |
| BOUNDARY_F1 | 0.4365 |
| SKELETON_F1 | 0.2752 |
| ASSD | 3.9638 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 7  0 0  46 10  H -92 V -12
WIRE2 255 144 13  0 0  44 15  H -48
WIRE2 0 228 7  0 0  45 10  H 124
WIRE2 255 120 12  0 0  47 15  H -129 V -12
WIRE2 255 132 13  0 0  48 18  H -45
WIRE2 0 180 11  0 0  49 15  H 146 V 12
WIRE2 255 96 11  0 0  46 15  H -196
WIRE2 0 24 8  0 0  45 10  H 131 V -12
WIRE2 255 204 8  0 0  46 12  H -65 V -12
WIRE2 0 72 7  0 0  49 10  H 183 V 12
WIRE2 0 36 11  0 0  0 0  H 255
WIRE2 255 108 10  0 0  43 14  H -52
WIRE2 255 24 13  0 0  48 15  H -203
WIRE2 0 12 13  0 0  44 15  H 207 V 12
WIRE2 0 216 10  0 0  45 12  H 187 V -12
WIRE2 255 48 8  0 0  44 14  H -90
WIRE2 255 168 9  0 0  49 14  H -222
WIRE2 255 192 13  0 0  46 15  H -47
WIRE2 0 204 10  0 0  49 14  H 25 V -12 H 212
WIRE2 255 84 12  0 0  44 15  H -185
```
</details>

---

### Sample 146: manhattan_eval_00109

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00109.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00109_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4850 |
| DICE | 0.6532 |
| BOUNDARY_F1 | 0.4915 |
| SKELETON_F1 | 0.2392 |
| ASSD | 3.1820 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 120 7  0 0  46 10  H -50 V 12
WIRE2 0 228 10  0 0  45 12  H 43 V -12
WIRE2 255 240 10  0 0  47 15  H -73 V -12 V -12 H -181
WIRE2 255 168 10  0 0  45 16  H -177
WIRE2 255 192 7  0 0  48 13  H -17 V -12 H -196
WIRE2 0 60 9  0 0  46 11  H 133 V -12
WIRE2 0 72 9  0 0  43 12  H 226
WIRE2 0 12 10  0 0  40 13  H 148 V 12 V 12 V 12 V 12
WIRE2 255 108 7  0 0  43 11  H -184
WIRE2 0 216 8  0 0  46 13  H 119 V 12
WIRE2 0 156 10  0 0  47 15  H 176 V -12
WIRE2 0 180 12  0 0  44 17  H 232 V 12
WIRE2 255 144 10  0 0  45 14  H -254
WIRE2 255 24 9  0 0  47 15  H -52 V -12 H -50
WIRE2 255 36 8  0 0  49 13  H -81 V 12
WIRE2 0 48 7  0 0  45 11  H 99 V -12
WIRE2 0 96 8  0 0  44 11  H 227 V -12
WIRE2 255 132 13  0 0  44 15  H -255
WIRE2 255 204 8  0 0  45 14  H -16 V -12
```
</details>

---

### Sample 147: manhattan_eval_00110

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00110.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00110_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3506 |
| DICE | 0.5192 |
| BOUNDARY_F1 | 0.4597 |
| SKELETON_F1 | 0.2042 |
| ASSD | 3.4533 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 10  0 0  43 13  H -112 V -12
WIRE2 0 108 10  0 0  43 13  H 87
WIRE2 255 120 7  0 0  43 10  H -128 V 12 V 12 V 12 V 12
WIRE2 0 12 12  0 0  46 17  H 96 V 12
WIRE2 0 156 11  0 0  45 14  H 32
WIRE2 255 144 7  0 0  43 13  H -223 V 12
WIRE2 255 228 10  0 0  44 15  H -231 V -12
WIRE2 0 24 7  0 0  45 11  H 67 V -12
WIRE2 255 216 8  0 0  47 12  H -126 V -12
WIRE2 0 36 7  0 0  43 10  H 135
WIRE2 255 72 11  0 0  46 16  H -81
WIRE2 255 204 7  0 0  43 10  H -216
WIRE2 0 48 7  0 0  47 13  H 137
WIRE2 0 132 7  0 0  48 11  H 104
WIRE2 255 96 7  0 0  49 11  H -82 V -12
WIRE2 0 60 7  0 0  49 11  H 171 V 12
WIRE2 255 168 9  0 0  44 14  H -92
WIRE2 0 192 7  0 0  45 12  H 165 V -12
```
</details>

---

### Sample 148: manhattan_eval_00111

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00111.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00111_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4791 |
| DICE | 0.6479 |
| BOUNDARY_F1 | 0.5875 |
| SKELETON_F1 | 0.5583 |
| ASSD | 3.1883 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 207 11  0 0  0 0  H 255
WIRE2 0 192 13  0 0  49 16  H 152
WIRE2 255 180 13  0 0  44 16  H -147 V 15
WIRE2 0 12 8  0 0  47 12  H 217 V 15
WIRE2 0 72 9  0 0  48 13  H 173 V -15
WIRE2 0 57 12  0 0  43 18  H 105
WIRE2 255 222 8  0 0  43 13  H -31 V 15
WIRE2 255 162 9  0 0  46 15  H -117 V 15 H -103
WIRE2 0 147 10  0 0  44 14  H 230 V -15
WIRE2 255 117 9  0 0  44 15  H -25 V -15
WIRE2 255 132 10  0 0  48 13  H -25 V 15 V 15 H -197
WIRE2 0 237 8  0 0  43 12  H 116 V -15
WIRE2 0 102 11  0 0  42 14  H 46 V 15
WIRE2 0 177 7  0 0  45 11  H 26 V -15
WIRE2 255 27 11  0 0  46 16  H -126 V 15 V 15 V 15 V 15
WIRE2 0 42 8  0 0  44 11  H 199 V 15
WIRE2 255 117 12  0 0  44 17  H -25 V 15 V 15 V 15 H -179
WIRE2 0 24 8  0 0  44 10  H 85 V 15
```
</details>

---

### Sample 149: manhattan_eval_00112

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00112.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00112_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4878 |
| DICE | 0.6557 |
| BOUNDARY_F1 | 0.5143 |
| SKELETON_F1 | 0.4231 |
| ASSD | 3.4179 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 164 11  0 0  46 14  H -25 V -16 V -16 V -16 V -16
WIRE2 255 124 13  0 0  49 15  H -25 V -16 V -16 V -16 V -16
WIRE2 255 172 11  0 0  44 17  H -17
WIRE2 255 12 8  0 0  44 12  H -178
WIRE2 255 28 8  0 0  0 0  H -255
WIRE2 255 236 12  0 0  44 17  H -131
WIRE2 0 220 7  0 0  43 11  H 159 V -16 V -16 V -16 H 43
WIRE2 0 92 7  0 0  48 10  H 248 V 16
WIRE2 255 204 11  0 0  47 14  H -28 V -16
WIRE2 255 60 11  0 0  48 17  H -13 V -16
WIRE2 255 140 9  0 0  47 11  H -25 V -16
WIRE2 255 44 12  0 0  45 17  H -13 V 16
WIRE2 255 108 8  0 0  43 13  H -122
WIRE2 0 244 12  0 0  43 18  H 116
WIRE2 0 76 10  0 0  46 13  H 140 V -16 V -16 H 31
WIRE2 0 52 10  0 0  48 13  H 89 V 16 H 33
```
</details>

---

### Sample 150: manhattan_eval_00113

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00113.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00113_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6472 |
| DICE | 0.7858 |
| BOUNDARY_F1 | 0.5818 |
| SKELETON_F1 | 0.2762 |
| ASSD | 3.5794 |
| HD95 | 13.6015 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 156 8  0 0  0 0  H 255
WIRE2 0 168 12  0 0  46 16  H 151 V -12
WIRE2 0 132 13  0 0  49 16  H 28 V -12
WIRE2 255 24 13  0 0  0 0  H -255
WIRE2 0 216 12  0 0  44 18  H 205 V -12 H 16
WIRE2 0 228 10  0 0  0 0  H 255
WIRE2 255 12 10  0 0  0 0  H -255
WIRE2 0 96 11  0 0  49 14  H 128
WIRE2 0 120 7  0 0  44 11  H 71 V 12
WIRE2 255 48 8  0 0  0 0  H -255
WIRE2 0 108 10  0 0  47 16  H 28
WIRE2 255 180 12  0 0  44 17  H -254
WIRE2 255 60 12  0 0  0 0  H -255
WIRE2 255 72 10  0 0  48 14  H -218
WIRE2 0 84 8  0 0  48 12  H 181 V -12
WIRE2 0 144 7  0 0  46 11  H 50
WIRE2 255 36 13  0 0  49 19  H -55
WIRE2 0 192 10  0 0  49 14  H 242
WIRE2 255 204 11  0 0  44 17  H -179
WIRE2 0 117 7  0 0  40 13  H 48
WIRE2 255 240 10  0 0  0 0  H -255
```
</details>

---

### Sample 151: manhattan_eval_00114

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00114.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00114_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7276 |
| DICE | 0.8423 |
| BOUNDARY_F1 | 0.8471 |
| SKELETON_F1 | 0.8173 |
| ASSD | 1.4756 |
| HD95 | 8.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 46 13  0 0  0 0  H 255
WIRE2 255 183 7  0 0  47 12  H -44 V 17
WIRE2 0 12 7  0 0  48 10  H 92 V 17
WIRE2 255 233 9  0 0  46 12  H -247
WIRE2 0 165 13  0 0  41 18  H 110 V 17
WIRE2 255 97 7  0 0  0 0  H -255
WIRE2 255 29 13  0 0  43 15  H -99 V 17 V 17 H -35
WIRE2 255 216 9  0 0  45 11  H -133
WIRE2 0 131 9  0 0  43 14  H 233 V -17
WIRE2 0 80 7  0 0  46 11  H 39
WIRE2 0 114 11  0 0  44 14  H 153 V 17
WIRE2 0 63 11  0 0  45 16  H 79 V 17
WIRE2 0 199 9  0 0  43 13  H 174
WIRE2 0 148 12  0 0  0 0  H 255
```
</details>

---

### Sample 152: manhattan_eval_00115

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00115.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00115_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5431 |
| DICE | 0.7039 |
| BOUNDARY_F1 | 0.7114 |
| SKELETON_F1 | 0.6460 |
| ASSD | 2.5689 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 162 10  0 0  0 0  H -255
WIRE2 255 102 7  0 0  0 0  H -255
WIRE2 255 117 10  0 0  0 0  H -255
WIRE2 0 207 13  0 0  45 16  H 144 V 15
WIRE2 0 132 13  0 0  49 17  H 25 V 15 V 15 H 16
WIRE2 0 12 7  0 0  0 0  H 255
WIRE2 0 72 7  0 0  45 10  H 102
WIRE2 255 222 12  0 0  48 18  H -43 V 15
WIRE2 0 87 12  0 0  47 16  H 59 V -15 H 21
WIRE2 255 42 7  0 0  48 11  H -51 V -15 V -15 H -21
WIRE2 0 192 13  0 0  49 18  H 57
WIRE2 255 237 8  0 0  42 10  H -25 V -15
WIRE2 0 177 8  0 0  44 11  H 32
WIRE2 0 27 11  0 0  0 0  H 255
WIRE2 255 57 12  0 0  46 17  H -183 V 15
WIRE2 255 147 9  0 0  47 13  H -25 V -15 V -15 H -15
WIRE2 255 12 7  0 0  0 0  H -255
WIRE2 255 21 11  0 0  49 17  H -55
WIRE2 255 182 12  0 0  44 15  H -19
```
</details>

---

### Sample 153: manhattan_eval_00116

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00116.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00116_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5838 |
| DICE | 0.7373 |
| BOUNDARY_F1 | 0.5402 |
| SKELETON_F1 | 0.3739 |
| ASSD | 3.0875 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 177 9  0 0  0 0  H 228 V -15 H 27
WIRE2 255 117 10  0 0  47 14  H -196 V -15 V -15 H -17
WIRE2 0 132 13  0 0  0 0  H 255
WIRE2 0 207 13  0 0  44 15  H 194 V -15
WIRE2 0 222 9  0 0  47 12  H 30 V 15
WIRE2 0 192 9  0 0  48 12  H 154 V -15
WIRE2 255 27 11  0 0  45 14  H -32 V -15
WIRE2 255 12 10  0 0  40 16  H -25 V 15 V 15 H -161
WIRE2 255 42 7  0 0  48 11  H -63 V 15 H -50
WIRE2 0 102 11  0 0  47 15  H 45 V 15
WIRE2 0 72 10  0 0  49 16  H 110 V -15
WIRE2 0 27 7  0 0  43 13  H 118 V 15 V 15 V 15 V 15
WIRE2 0 147 13  0 0  0 0  H 255
WIRE2 0 87 10  0 0  46 14  H 56
WIRE2 0 162 9  0 0  44 12  H 82 V -15
WIRE2 0 57 10  0 0  0 0  H 255
WIRE2 0 237 9  0 0  47 11  H 101 V -15 V -15 H 103
WIRE2 0 12 7  0 0  47 12  H 117 V 15 V 15 V 15 V 15
WIRE2 255 150 11  0 0  48 17  H -44
```
</details>

---

### Sample 154: manhattan_eval_00117

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00117.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00117_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4011 |
| DICE | 0.5726 |
| BOUNDARY_F1 | 0.3933 |
| SKELETON_F1 | 0.2749 |
| ASSD | 3.8795 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 148 9  0 0  0 0  H -255
WIRE2 255 208 8  0 0  48 10  H -125 V 17
WIRE2 255 233 9  0 0  46 12  H -101
WIRE2 0 31 7  0 0  49 10  H 177 V -17
WIRE2 255 221 8  0 0  43 12  H -62
WIRE2 0 46 13  0 0  48 17  H 70 V 17
WIRE2 255 131 12  0 0  0 0  H -255
WIRE2 0 80 10  0 0  48 13  H 44
WIRE2 255 63 7  0 0  46 10  H -53
WIRE2 0 165 7  0 0  49 11  H 191 V 17
WIRE2 255 114 13  0 0  49 17  H -180 V -17 V -17 V -17 V -17
WIRE2 255 12 12  0 0  46 15  H -29 V 17
WIRE2 255 182 9  0 0  49 14  H -57
```
</details>

---

### Sample 155: manhattan_eval_00118

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00118.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00118_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6977 |
| DICE | 0.8219 |
| BOUNDARY_F1 | 0.8186 |
| SKELETON_F1 | 0.7907 |
| ASSD | 1.7295 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 148 10  0 0  47 13  H 230 V 17
WIRE2 0 131 11  0 0  47 15  H 236
WIRE2 0 216 11  0 0  43 15  H 205 V -17
WIRE2 255 114 11  0 0  49 16  H -211 V -17
WIRE2 255 46 11  0 0  48 14  H -199 V 17 V 17 V 17 V 17 H -37
WIRE2 0 97 11  0 0  49 15  H 38
WIRE2 255 12 13  0 0  0 0  H -255
WIRE2 255 233 7  0 0  46 11  H -184 V -17
WIRE2 255 80 10  0 0  49 13  H -49 V -17
WIRE2 255 165 12  0 0  45 14  H -47
WIRE2 255 182 7  0 0  0 0  H -255
WIRE2 255 29 11  0 0  48 14  H -156
WIRE2 255 63 7  0 0  49 11  H -25 V 17
```
</details>

---

### Sample 156: manhattan_eval_00119

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00119.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00119_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5147 |
| DICE | 0.6796 |
| BOUNDARY_F1 | 0.4056 |
| SKELETON_F1 | 0.2989 |
| ASSD | 3.9181 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 108 10  0 0  0 0  H 141
WIRE2 255 204 7  0 0  48 10  H -143 V 12 V 12 H -112
WIRE2 0 156 10  0 0  49 14  H 26 V -12
WIRE2 255 12 9  0 0  44 12  H -232 V 12
WIRE2 255 72 8  0 0  43 13  H -162 V 12
WIRE2 255 144 8  0 0  47 11  H -79 V 12
WIRE2 255 24 12  0 0  42 14  H -25 V -12
WIRE2 0 240 13  0 0  47 17  H 168 V -12 V -12 H 19
WIRE2 255 84 7  0 0  43 12  H -87
WIRE2 0 60 13  0 0  45 16  H 161 V 12 V 12 V 12 V 12
WIRE2 0 132 12  0 0  45 15  H 43 V -12
WIRE2 0 192 8  0 0  46 13  H 99 V 12 V 12 V 12 H 32
WIRE2 0 48 13  0 0  0 0  H 255
WIRE2 0 168 13  0 0  45 17  H 33 V -12
WIRE2 0 120 10  0 0  46 14  H 28 V -12 V -12 V -12 V -12
WIRE2 255 36 12  0 0  44 17  H -25 V -12
```
</details>

---

### Sample 157: manhattan_eval_00120

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00120.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00120_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5379 |
| DICE | 0.6995 |
| BOUNDARY_F1 | 0.6377 |
| SKELETON_F1 | 0.6568 |
| ASSD | 3.4175 |
| HD95 | 27.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 192 7  0 0  45 10  H 67 V -19
WIRE2 255 201 7  0 0  48 10  H -130 V 19 H -115
WIRE2 0 12 10  0 0  45 13  H 253
WIRE2 0 145 8  0 0  46 14  H 224
WIRE2 0 220 11  0 0  43 17  H 92 V 19 H 158
WIRE2 255 164 12  0 0  43 17  H -58 V -19
WIRE2 255 31 9  0 0  47 13  H -121 V 19
WIRE2 255 126 10  0 0  0 0  H -255
WIRE2 255 107 13  0 0  47 15  H -134
WIRE2 255 69 12  0 0  43 16  H -34 V 19 H -112
WIRE2 255 50 8  0 0  47 10  H -67 V 19
WIRE2 255 183 8  0 0  48 11  H -112 V 19 V 19 H -11
WIRE2 255 88 11  0 0  46 15  H -168
WIRE2 255 129 10  0 0  44 13  H -48 V -19 V -19 H -59
```
</details>

---

### Sample 158: manhattan_eval_00121

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00121.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00121_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5159 |
| DICE | 0.6806 |
| BOUNDARY_F1 | 0.6792 |
| SKELETON_F1 | 0.6617 |
| ASSD | 3.0631 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 148 8  0 0  46 13  H -52 V 17 V 17 H -109
WIRE2 0 29 7  0 0  0 0  H 255
WIRE2 255 233 13  0 0  49 17  H -95 V -17 V -17 H -51
WIRE2 255 216 10  0 0  47 14  H -68
WIRE2 255 80 13  0 0  44 15  H -70 V -17
WIRE2 255 63 13  0 0  47 16  H -54
WIRE2 255 12 7  0 0  47 11  H -187
WIRE2 255 165 10  0 0  48 15  H -23 V -17
WIRE2 0 46 13  0 0  45 17  H 103 V -17 H 136
WIRE2 255 114 11  0 0  43 17  H -141 V 17
WIRE2 0 182 10  0 0  43 16  H 58 V -17
WIRE2 255 199 8  0 0  45 12  H -122
WIRE2 0 97 9  0 0  40 13  H 73 V 17
```
</details>

---

### Sample 159: manhattan_eval_00122

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00122.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00122_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3873 |
| DICE | 0.5584 |
| BOUNDARY_F1 | 0.4333 |
| SKELETON_F1 | 0.3087 |
| ASSD | 3.6081 |
| HD95 | 13.5349 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 46 10  0 0  43 13  H 105 V -17
WIRE2 255 29 10  0 0  44 13  H -89 V 17
WIRE2 255 165 12  0 0  45 17  H -140 V 17
WIRE2 0 107 11  0 0  46 16  H 92 V -17
WIRE2 0 216 7  0 0  48 10  H 252
WIRE2 255 80 10  0 0  0 0  H -255
WIRE2 255 12 12  0 0  48 18  H -25 V 17
WIRE2 0 148 7  0 0  44 10  H 79 V 17
WIRE2 255 63 7  0 0  49 11  H -120 V 17 H -26
WIRE2 255 182 10  0 0  48 13  H -31 V 17
WIRE2 255 233 10  0 0  43 16  H -148 V -17
WIRE2 0 131 8  0 0  48 13  H 171 V 17 V 17 V 17 H 25
WIRE2 255 94 7  0 0  43 10  H -125 V 17 H -10
WIRE2 255 199 8  0 0  43 12  H -25 V 17
WIRE2 255 114 7  0 0  43 13  H -60 V -17
WIRE2 0 202 11  0 0  45 13  H 67 V 17
```
</details>

---

### Sample 160: manhattan_eval_00123

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00123.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00123_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6444 |
| DICE | 0.7837 |
| BOUNDARY_F1 | 0.7229 |
| SKELETON_F1 | 0.7266 |
| ASSD | 3.1571 |
| HD95 | 25.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 222 13  0 0  0 0  H 255
WIRE2 255 107 13  0 0  48 15  H -170 V -19
WIRE2 255 145 8  0 0  46 13  H -44
WIRE2 255 240 11  0 0  45 13  H -126 V -19
WIRE2 0 164 7  0 0  43 11  H 141 V 19
WIRE2 255 183 12  0 0  49 15  H -189 V 19 H -64
WIRE2 0 202 11  0 0  49 17  H 32 V -19 V -19 H 150
WIRE2 0 69 12  0 0  47 17  H 210 V -19
WIRE2 0 50 13  0 0  45 18  H 29 V 19
WIRE2 255 126 8  0 0  46 11  H -51 V 19 V 19 H -25
WIRE2 0 31 11  0 0  48 14  H 37 V 19
WIRE2 255 88 9  0 0  44 11  H -25 V -19
WIRE2 0 12 10  0 0  48 16  H 33 V 19
```
</details>

---

### Sample 161: manhattan_eval_00124

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00124.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00124_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4781 |
| DICE | 0.6469 |
| BOUNDARY_F1 | 0.4577 |
| SKELETON_F1 | 0.3336 |
| ASSD | 3.5399 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 168 8  0 0  0 0  H 94 V -12 H 161
WIRE2 255 180 11  0 0  48 15  H -125 V 12 H -127
WIRE2 0 156 8  0 0  47 11  H 57 V -12 H 178
WIRE2 255 228 13  0 0  47 18  H -63 V -12
WIRE2 255 24 7  0 0  0 0  H -117 V 12 H -138
WIRE2 255 108 9  0 0  43 14  H -34 V 12
WIRE2 0 216 13  0 0  43 17  H 135 V 12
WIRE2 255 192 11  0 0  44 16  H -37 V -12
WIRE2 255 72 7  0 0  0 0  H -255
WIRE2 0 36 7  0 0  49 11  H 97 V -12
WIRE2 255 144 12  0 0  44 15  H -25 V 12
WIRE2 0 12 11  0 0  45 14  H 91 V 12
WIRE2 255 120 11  0 0  43 16  H -58 V -12
WIRE2 0 84 13  0 0  49 16  H 185 V 12
WIRE2 255 204 12  0 0  48 15  H -41 V -12
WIRE2 0 132 9  0 0  0 0  H 255
WIRE2 255 48 13  0 0  44 18  H -193 V -12
WIRE2 255 60 12  0 0  43 17  H -177 V -12
```
</details>

---

### Sample 162: manhattan_eval_00125

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00125.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00125_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3875 |
| DICE | 0.5585 |
| BOUNDARY_F1 | 0.4725 |
| SKELETON_F1 | 0.3232 |
| ASSD | 3.2311 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 181 9  0 0  46 13  H 91 V 13 V 13 V 13
WIRE2 255 155 7  0 0  0 0  H -255
WIRE2 0 129 10  0 0  0 0  H 255
WIRE2 0 116 7  0 0  44 12  H 89 V -13 H 142
WIRE2 0 194 12  0 0  44 17  H 110 V 13 H 46
WIRE2 255 25 10  0 0  44 16  H -43 V -13 V -13 H -210
WIRE2 255 142 8  0 0  43 10  H -38 V 13
WIRE2 0 233 12  0 0  46 16  H 86 V -13
WIRE2 0 38 9  0 0  47 11  H 173
WIRE2 0 207 7  0 0  46 10  H 86
WIRE2 255 64 11  0 0  46 14  H -225 V -13
WIRE2 0 103 7  0 0  47 10  H 45
WIRE2 0 168 7  0 0  47 13  H 89 V 13
WIRE2 255 220 10  0 0  45 14  H -68 V 13
WIRE2 255 51 10  0 0  43 15  H -40 V -13
WIRE2 255 77 9  0 0  44 11  H -199
WIRE2 255 90 9  0 0  45 13  H -169
WIRE2 255 12 8  0 0  49 12  H -38 V 13
WIRE2 255 110 8  0 0  47 12  H -36
WIRE2 255 132 9  0 0  47 11  H -36 V 13
```
</details>

---

### Sample 163: manhattan_eval_00126

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00126.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00126_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4167 |
| DICE | 0.5882 |
| BOUNDARY_F1 | 0.4576 |
| SKELETON_F1 | 0.3256 |
| ASSD | 3.4518 |
| HD95 | 13.0384 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 221 10  0 0  47 12  H 47
WIRE2 255 182 7  0 0  0 0  H -255
WIRE2 0 110 8  0 0  45 10  H 68
WIRE2 255 207 10  0 0  49 15  H -98 V 17
WIRE2 255 165 7  0 0  45 13  H -233
WIRE2 0 148 8  0 0  48 14  H 194 V -17
WIRE2 0 63 10  0 0  0 0  H 255
WIRE2 255 12 7  0 0  44 10  H -151 V 17
WIRE2 255 233 8  0 0  49 12  H -61 V -17 H -17
WIRE2 255 194 11  0 0  0 0  H -255
WIRE2 255 80 8  0 0  46 10  H -99 V -17 V -17 V -17 H -10
WIRE2 0 46 12  0 0  47 16  H 91 V -17
WIRE2 255 131 8  0 0  49 10  H -65 V -17 V -17 V -17 V -17
WIRE2 255 29 12  0 0  48 15  H -119
WIRE2 255 97 11  0 0  48 16  H -166 V -17 V -17 H -27
WIRE2 0 126 11  0 0  43 14  H 66
WIRE2 255 73 9  0 0  44 14  H -72 V -17
```
</details>

---

### Sample 164: manhattan_eval_00127

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00127.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00127_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5645 |
| DICE | 0.7216 |
| BOUNDARY_F1 | 0.4500 |
| SKELETON_F1 | 0.3701 |
| ASSD | 3.9606 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 10  0 0  46 13  H 58 V 14
WIRE2 255 54 11  0 0  42 15  H -171
WIRE2 255 194 7  0 0  43 10  H -252
WIRE2 255 222 13  0 0  45 18  H -44 V -14
WIRE2 0 166 13  0 0  47 16  H 226 V 14
WIRE2 0 96 10  0 0  47 15  H 128 V 14 H 102
WIRE2 255 138 13  0 0  44 15  H -254
WIRE2 255 26 11  0 0  43 14  H -61
WIRE2 0 40 12  0 0  43 17  H 45
WIRE2 255 68 9  0 0  49 14  H -27 V 14 V 14 H -22
WIRE2 255 110 12  0 0  48 16  H -211
WIRE2 0 124 12  0 0  46 17  H 231
WIRE2 255 180 10  0 0  0 0  H -255
WIRE2 255 152 10  0 0  0 0  H -255
WIRE2 255 208 10  0 0  49 15  H -145
WIRE2 255 236 12  0 0  43 15  H -61 V -14
WIRE2 255 82 9  0 0  44 11  H -25 V 14 V 14 H -122
WIRE2 255 12 11  0 0  49 16  H -47
WIRE2 255 102 12  0 0  47 16  H -42
```
</details>

---

### Sample 165: manhattan_eval_00128

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00128.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00128_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6191 |
| DICE | 0.7647 |
| BOUNDARY_F1 | 0.7377 |
| SKELETON_F1 | 0.7458 |
| ASSD | 1.9683 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 233 10  0 0  46 12  H -71 V -17 V -17 V -17 V -17
WIRE2 255 165 10  0 0  49 13  H -195
WIRE2 0 46 13  0 0  0 0  H 255
WIRE2 0 148 13  0 0  44 18  H 231 V -17
WIRE2 255 97 7  0 0  0 0  H -255
WIRE2 0 63 12  0 0  48 15  H 158
WIRE2 255 114 8  0 0  48 12  H -254
WIRE2 255 29 10  0 0  49 15  H -90
WIRE2 255 80 12  0 0  48 15  H -88 V 17
WIRE2 255 131 10  0 0  49 15  H -83 V 17
WIRE2 255 12 9  0 0  49 11  H -113 V 17
WIRE2 0 199 8  0 0  45 11  H 135
WIRE2 0 182 10  0 0  49 13  H 82
WIRE2 255 126 10  0 0  44 15  H -12
WIRE2 0 216 7  0 0  45 11  H 234 V -17
```
</details>

---

### Sample 166: manhattan_eval_00129

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00129.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00129_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5028 |
| DICE | 0.6692 |
| BOUNDARY_F1 | 0.3747 |
| SKELETON_F1 | 0.2227 |
| ASSD | 4.5783 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 192 7  0 0  45 11  H 68 V -15
WIRE2 255 120 11  0 0  48 15  H -121
WIRE2 255 102 12  0 0  45 16  H -126 V 15 H -21
WIRE2 255 147 13  0 0  45 18  H -199 V -15
WIRE2 255 117 12  0 0  45 18  H -51
WIRE2 255 132 11  0 0  48 17  H -76 V -15
WIRE2 255 162 7  0 0  0 0  H -255
WIRE2 255 177 7  0 0  46 13  H -124 V 15
WIRE2 0 207 7  0 0  47 10  H 26 V 15
WIRE2 255 12 12  0 0  48 18  H -167
WIRE2 0 222 12  0 0  45 17  H 23
WIRE2 255 237 13  0 0  49 16  H -224 V -15
WIRE2 255 87 10  0 0  49 15  H -122 V -15 V -15 H -112
WIRE2 255 72 10  0 0  43 14  H -25 V -15 H -32
WIRE2 255 42 12  0 0  47 18  H -216 V -15
WIRE2 0 57 12  0 0  45 16  H 63 V 15
WIRE2 255 27 12  0 0  44 16  H -132 V 15
WIRE2 255 21 12  0 0  49 16  H -78
WIRE2 0 138 11  0 0  43 16  H 137 V -15
WIRE2 0 182 11  0 0  46 13  H 42 V -15
```
</details>

---

### Sample 167: manhattan_eval_00130

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00130.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00130_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4675 |
| DICE | 0.6371 |
| BOUNDARY_F1 | 0.4580 |
| SKELETON_F1 | 0.2712 |
| ASSD | 5.2874 |
| HD95 | 23.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 228 12  0 0  44 16  H -27 V -12 H -22
WIRE2 255 156 9  0 0  46 11  H -142 V -12
WIRE2 255 84 9  0 0  46 14  H -49 V -12 V -12 H -33
WIRE2 0 132 8  0 0  46 12  H 43
WIRE2 255 96 10  0 0  45 16  H -61 V 12
WIRE2 0 36 13  0 0  44 16  H 81 V 12
WIRE2 0 24 13  0 0  43 15  H 162
WIRE2 255 216 11  0 0  47 14  H -25 V 12 H -24
WIRE2 255 72 10  0 0  48 15  H -37 V 12 V 12 V 12 V 12
WIRE2 0 204 11  0 0  44 14  H 64 V -12
WIRE2 255 144 10  0 0  48 13  H -127
WIRE2 0 180 11  0 0  46 14  H 31 V -12 H 207
WIRE2 0 120 13  0 0  46 15  H 227
WIRE2 255 48 10  0 0  44 13  H -33 V 12
WIRE2 255 240 13  0 0  47 16  H -44 V -12
WIRE2 255 108 11  0 0  49 17  H -47
WIRE2 0 60 10  0 0  46 16  H 35 V 12
WIRE2 255 168 12  0 0  44 15  H -208 V 12
WIRE2 255 192 10  0 0  48 16  H -90 V 12
WIRE2 255 204 7  0 0  43 11  H -28 V -12 V -12 V -12 V -12
WIRE2 255 12 13  0 0  43 17  H -179
```
</details>

---

### Sample 168: manhattan_eval_00131

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00131.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00131_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6487 |
| DICE | 0.7869 |
| BOUNDARY_F1 | 0.7271 |
| SKELETON_F1 | 0.5747 |
| ASSD | 2.3362 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 110 10  0 0  45 12  H 64 V -12
WIRE2 0 228 9  0 0  43 12  H 48 V -12 V -12 H 116
WIRE2 0 168 13  0 0  0 0  H 255
WIRE2 255 180 11  0 0  0 0  H -255
WIRE2 255 192 8  0 0  45 14  H -96
WIRE2 255 240 8  0 0  0 0  H -255
WIRE2 255 144 8  0 0  47 13  H -111
WIRE2 0 204 13  0 0  49 15  H 25 V -12
WIRE2 255 84 9  0 0  42 12  H -93 V -12
WIRE2 255 216 12  0 0  48 17  H -218 V -12
WIRE2 0 36 8  0 0  49 12  H 188 V 12 V 12 H 32
WIRE2 0 96 9  0 0  46 14  H 133 V -12
WIRE2 255 12 8  0 0  0 0  H -255
WIRE2 255 72 12  0 0  43 17  H -101 V -12
WIRE2 0 120 10  0 0  42 14  H 61 V -12 V -12 V -12 V -12
WIRE2 0 156 13  0 0  47 15  H 73 V -12
WIRE2 0 132 11  0 0  47 16  H 127 V 12 H 42
WIRE2 255 60 13  0 0  46 19  H -53
WIRE2 0 24 12  0 0  47 16  H 189 V 12 V 12 V 12 V 12 H 25
WIRE2 0 48 11  0 0  48 16  H 112
```
</details>

---

### Sample 169: manhattan_eval_00132

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00132.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00132_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3551 |
| DICE | 0.5241 |
| BOUNDARY_F1 | 0.5185 |
| SKELETON_F1 | 0.2215 |
| ASSD | 3.4845 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 7  0 0  43 11  H 85 V 15
WIRE2 0 222 11  0 0  47 15  H 124 V -15
WIRE2 255 12 10  0 0  42 16  H -185
WIRE2 0 42 9  0 0  44 14  H 132 V 15
WIRE2 0 207 12  0 0  48 18  H 94
WIRE2 0 132 11  0 0  43 14  H 109 V 15 H 40
WIRE2 255 177 8  0 0  48 13  H -165 V -15
WIRE2 255 27 12  0 0  49 17  H -145
WIRE2 0 87 12  0 0  0 0  H 255
WIRE2 255 162 10  0 0  47 13  H -140 V -15
WIRE2 255 72 8  0 0  0 0  H -255
WIRE2 255 147 12  0 0  46 15  H -76 V 15 V 15 H -10
WIRE2 255 102 13  0 0  43 17  H -136 V 15
WIRE2 255 192 9  0 0  47 14  H -244 V 15 V 15 H -11
WIRE2 255 117 13  0 0  43 18  H -124 V 15
WIRE2 255 237 9  0 0  47 11  H -57 V 15
WIRE2 255 57 8  0 0  0 0  H -255
```
</details>

---

### Sample 170: manhattan_eval_00133

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00133.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00133_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6515 |
| DICE | 0.7890 |
| BOUNDARY_F1 | 0.7512 |
| SKELETON_F1 | 0.7492 |
| ASSD | 2.2306 |
| HD95 | 17.2627 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 145 7  0 0  46 11  H 217 V 19
WIRE2 0 126 8  0 0  0 0  H 255
WIRE2 255 240 9  0 0  0 0  H -255
WIRE2 0 107 13  0 0  0 0  H 255
WIRE2 255 202 7  0 0  47 12  H -158
WIRE2 255 183 7  0 0  45 11  H -25 V 19 H -79
WIRE2 0 88 12  0 0  46 18  H 161 V -19
WIRE2 0 50 12  0 0  45 15  H 103 V -19 H 148
WIRE2 255 31 12  0 0  49 16  H -27 V -19
WIRE2 0 12 7  0 0  47 13  H 28 V 19
WIRE2 255 221 10  0 0  49 16  H -99 V -19 V -19 V -19 H -11
WIRE2 0 69 8  0 0  45 13  H 54 V -19
WIRE2 0 26 8  0 0  47 14  H 26 V 19
WIRE2 0 230 7  0 0  46 13  H 128 V -19 V -19 V -19 V -19 H 10
```
</details>

---

### Sample 171: manhattan_eval_00134

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00134.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00134_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.0021 |
| DICE | 0.0041 |
| BOUNDARY_F1 | 0.0098 |
| SKELETON_F1 | 0.0007 |
| ASSD | 71.6000 |
| HD95 | 248.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 124 -13 12 15 0 0 13 255 124
WIRE2 255 166 -13 10 13 0 0 13 255 166
WIRE2 255 208 -13 8 12 0 0 0
WIRE2 0 220 13 12 17 0 0 0
WIRE2 255 92 11 9 14 0 0 0
WIRE2 0 76 11 11 14 0 0 0
WIRE2 0 44 8 7 10 0 0 0
WIRE2 0 12 12 13 16 0 0 0
WIRE2 0 148 13 13 18 0 0 0
WIRE2 255 28 12 12 17 0 0 0
WIRE2 0 194 12 13 16 0 0 0
WIRE2 255 103 8 7 11 0 0 0
WIRE2 255 60 10 11 14 0 0 0
WIRE2 255 236 11 10 16 0 0 0
WIRE2 255 155 12 12 16 0 0 0
WIRE2 0 51 7 11 11 0 0 0
WIRE2 0 182 12 11 16 0 0 0
WIRE2 255 117 10 11 15 0 0 0
WIRE2 0 31 12 11 14 0 0 0
WIRE2 255 211 7 7 11 0 0 0
WIRE2 255 172 10 8 13 0 0 0
WIRE2 255 88 10 11 16 0 0 0
WIRE2 0 138 12 12 14 0 0 0
WIRE2 0 63 13 12 16 0 0 0
WIRE2 255 97 11 11 14 0 0 0
WIRE2 255 110 7 7 11 0 0 0
WIRE2 255 25 11 11 16 0 0 0
```
</details>

---

### Sample 172: manhattan_eval_00135

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00135.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00135_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5094 |
| DICE | 0.6750 |
| BOUNDARY_F1 | 0.4712 |
| SKELETON_F1 | 0.3819 |
| ASSD | 3.8091 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 180 9  0 0  48 12  H -36 V -12
WIRE2 0 204 10  0 0  49 14  H 162 V -12
WIRE2 255 192 8  0 0  48 12  H -41 V -12
WIRE2 0 168 13  0 0  46 16  H 78 V -12
WIRE2 0 156 7  0 0  45 10  H 126 V 12
WIRE2 0 72 9  0 0  44 13  H 60 V -12
WIRE2 0 216 13  0 0  45 15  H 159 V -12
WIRE2 0 144 7  0 0  48 12  H 75 V -12
WIRE2 0 12 10  0 0  44 13  H 135
WIRE2 255 36 8  0 0  45 14  H -201 V 12
WIRE2 255 120 8  0 0  47 12  H -28 V -12
WIRE2 0 24 11  0 0  45 15  H 161 V -12 H 94
WIRE2 0 48 8  0 0  47 13  H 28 V 12
WIRE2 0 84 12  0 0  48 18  H 177 V -12 H 76
WIRE2 255 228 9  0 0  49 11  H -180 V -12
WIRE2 255 108 11  0 0  45 14  H -35 V 12
WIRE2 255 60 8  0 0  45 14  H -185
WIRE2 255 96 8  0 0  49 13  H -26 V 12
```
</details>

---

### Sample 173: manhattan_eval_00136

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00136.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00136_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4144 |
| DICE | 0.5860 |
| BOUNDARY_F1 | 0.4204 |
| SKELETON_F1 | 0.3001 |
| ASSD | 3.5845 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 114 13  0 0  0 0  H -200 V -17 V -17 V -17 V -17 H -55
WIRE2 0 12 8  0 0  43 10  H 106 V 17
WIRE2 255 29 11  0 0  47 13  H -193
WIRE2 255 46 11  0 0  49 16  H -134
WIRE2 0 165 10  0 0  44 16  H 46
WIRE2 0 182 11  0 0  45 17  H 201 V 17 V 17 V 17 H 44
WIRE2 255 90 7  0 0  44 10  H -97 V -17
WIRE2 255 199 9  0 0  47 14  H -141 V -17 V -17 V -17 V -17
WIRE2 255 131 12  0 0  47 17  H -169 V -17
WIRE2 0 216 10  0 0  48 14  H 106 V -17
WIRE2 255 233 10  0 0  47 15  H -36 V -17
WIRE2 0 148 10  0 0  47 13  H 65 V 17 V 17 H 179
WIRE2 0 63 11  0 0  44 13  H 108 V -17
WIRE2 0 207 9  0 0  45 13  H 33 V -17 V -17 H 10
```
</details>

---

### Sample 174: manhattan_eval_00137

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00137.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00137_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5037 |
| DICE | 0.6699 |
| BOUNDARY_F1 | 0.4583 |
| SKELETON_F1 | 0.3449 |
| ASSD | 3.8229 |
| HD95 | 23.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 38 13  0 0  0 0  H -255
WIRE2 255 126 11  0 0  49 15  H -223 V 13 V 13 V 13 V 13
WIRE2 255 182 9  0 0  43 12  H -52 V -13
WIRE2 0 25 7  0 0  44 11  H 173 V -13
WIRE2 0 194 12  0 0  45 17  H 110 V 13
WIRE2 255 110 8  0 0  46 13  H -25 V 13 H -13
WIRE2 255 168 7  0 0  44 10  H -45
WIRE2 255 155 10  0 0  46 15  H -198 V 13
WIRE2 0 12 8  0 0  46 14  H 17 V 13
WIRE2 0 207 8  0 0  45 14  H 21 V 13
WIRE2 0 51 12  0 0  48 17  H 91 V 13
WIRE2 0 220 7  0 0  46 13  H 16 V 13
WIRE2 255 64 9  0 0  0 0  H -255
WIRE2 255 142 12  0 0  46 17  H -65 V 13 V 13 H -73
WIRE2 255 90 10  0 0  46 14  H -139 V 13
WIRE2 255 103 8  0 0  47 11  H -25 V 13
WIRE2 255 12 10  0 0  44 12  H -30 V 13
WIRE2 0 233 8  0 0  44 12  H 27 V 13
```
</details>

---

### Sample 175: manhattan_eval_00138

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00138.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00138_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4684 |
| DICE | 0.6380 |
| BOUNDARY_F1 | 0.4996 |
| SKELETON_F1 | 0.4021 |
| ASSD | 3.2473 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 182 9  0 0  48 11  H 100 V 19 H 142
WIRE2 0 221 9  0 0  48 14  H 25 V 19
WIRE2 0 12 9  0 0  43 14  H 140 V 19
WIRE2 0 200 10  0 0  48 15  H 39 V 19
WIRE2 0 107 12  0 0  0 0  H 255
WIRE2 0 145 7  0 0  44 10  H 163 V 19
WIRE2 255 164 7  0 0  43 13  H -50 V -19
WIRE2 0 240 7  0 0  48 10  H 18 V -19
WIRE2 255 69 8  0 0  44 13  H -102 V 19
WIRE2 255 31 9  0 0  49 13  H -117 V 19
WIRE2 255 88 10  0 0  45 15  H -31 V 19 V 19 V 19 H -50
WIRE2 255 126 10  0 0  46 15  H -31
WIRE2 0 97 12  0 0  44 15  H 136 V -19
WIRE2 255 12 9  0 0  46 14  H -78 V 19
WIRE2 0 50 7  0 0  45 11  H 44 V -19
```
</details>

---

### Sample 176: manhattan_eval_00139

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00139.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00139_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4577 |
| DICE | 0.6280 |
| BOUNDARY_F1 | 0.5529 |
| SKELETON_F1 | 0.4263 |
| ASSD | 3.1495 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 182 7  0 0  40 10  H -64 V -17 H -48
WIRE2 255 199 11  0 0  47 14  H -43
WIRE2 255 131 7  0 0  0 0  H -255
WIRE2 255 29 12  0 0  48 15  H -198
WIRE2 255 114 7  0 0  45 13  H -168 V 17 V 17 V 17 H -75
WIRE2 255 165 7  0 0  49 10  H -32 V -17
WIRE2 255 12 7  0 0  46 13  H -110 V 17 V 17 H -34
WIRE2 255 233 12  0 0  0 0  H -255
WIRE2 255 216 9  0 0  46 15  H -25 V -17 H -14
WIRE2 0 77 8  0 0  44 14  H 222
WIRE2 0 107 7  0 0  46 13  H 73 V -17
WIRE2 255 46 9  0 0  47 14  H -148
WIRE2 0 90 10  0 0  49 16  H 137 V -17 H 118
WIRE2 255 148 13  0 0  48 18  H -143 V 17
WIRE2 0 63 10  0 0  45 13  H 66 V 17
```
</details>

---

### Sample 177: manhattan_eval_00140

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00140.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00140_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6668 |
| DICE | 0.8001 |
| BOUNDARY_F1 | 0.7998 |
| SKELETON_F1 | 0.7737 |
| ASSD | 1.8228 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 243 7  0 0  48 11  H 137 V -21 V -21 H 85
WIRE2 0 201 10  0 0  46 13  H 42 V 21
WIRE2 0 180 9  0 0  0 0  H 255
WIRE2 0 54 7  0 0  44 12  H 67 V 21
WIRE2 255 33 11  0 0  48 15  H -61 V 21
WIRE2 255 96 12  0 0  43 18  H -76
WIRE2 255 138 11  0 0  43 15  H -109 V -21 V -21 H -129
WIRE2 255 159 13  0 0  0 0  H -255
WIRE2 255 222 9  0 0  46 12  H -253
WIRE2 255 75 12  0 0  48 18  H -91 V 21
WIRE2 0 12 11  0 0  49 14  H 199
WIRE2 0 117 13  0 0  48 16  H 82 V 21
```
</details>

---

### Sample 178: manhattan_eval_00141

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00141.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00141_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6528 |
| DICE | 0.7899 |
| BOUNDARY_F1 | 0.7428 |
| SKELETON_F1 | 0.6957 |
| ASSD | 2.2083 |
| HD95 | 12.9612 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 124 10  0 0  0 0  H 255
WIRE2 0 220 12  0 0  0 0  H 255
WIRE2 255 208 12  0 0  0 0  H -255
WIRE2 0 236 8  0 0  0 0  H 255
WIRE2 255 60 9  0 0  46 12  H -255
WIRE2 0 92 11  0 0  47 16  H 144 V 16
WIRE2 255 12 8  0 0  49 10  H -100 V 16
WIRE2 0 28 7  0 0  45 12  H 100 V -16
WIRE2 0 188 7  0 0  47 12  H 100
WIRE2 255 76 7  0 0  44 13  H -98 V 16
WIRE2 255 140 8  0 0  43 12  H -190 V 16 V 16 H -56
WIRE2 0 44 11  0 0  0 0  H 255
WIRE2 0 156 10  0 0  45 16  H 41
WIRE2 255 172 7  0 0  46 10  H -45
WIRE2 0 108 10  0 0  45 14  H 35 V -16 V -16 H 100
WIRE2 0 196 9  0 0  49 12  H 85
WIRE2 0 112 9  0 0  49 12  H 30 V -16 V -16 V -16 V -16
```
</details>

---

### Sample 179: manhattan_eval_00142

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00142.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00142_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4499 |
| DICE | 0.6206 |
| BOUNDARY_F1 | 0.5761 |
| SKELETON_F1 | 0.5759 |
| ASSD | 3.2537 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 233 7  0 0  0 0  H -255
WIRE2 255 124 13  0 0  0 0  H -255
WIRE2 0 138 13  0 0  44 15  H 176 V 17
WIRE2 255 148 7  0 0  45 11  H -73
WIRE2 0 216 11  0 0  48 16  H 81 V -17
WIRE2 255 199 13  0 0  45 17  H -80
WIRE2 0 29 13  0 0  46 17  H 212 V -17
WIRE2 0 114 8  0 0  44 13  H 155 V 17
WIRE2 255 165 7  0 0  49 13  H -213 V 17
WIRE2 255 182 7  0 0  47 10  H -108
WIRE2 255 80 8  0 0  0 0  H -255
WIRE2 0 12 13  0 0  43 18  H 133 V 17 H 12
WIRE2 0 63 7  0 0  44 10  H 61 V -17
WIRE2 255 46 11  0 0  48 15  H -57 V 17
WIRE2 255 97 7  0 0  47 11  H -102 V 17
```
</details>

---

### Sample 180: manhattan_eval_00143

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00143.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00143_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4668 |
| DICE | 0.6365 |
| BOUNDARY_F1 | 0.4833 |
| SKELETON_F1 | 0.3711 |
| ASSD | 3.4393 |
| HD95 | 12.5300 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 117 12  0 0  45 14  H -115 V -15 H -15
WIRE2 255 207 12  0 0  45 16  H -177 V 15 H -78
WIRE2 255 132 10  0 0  49 14  H -126 V -15 V -15 V -15 V -15 H -115
WIRE2 255 147 10  0 0  44 15  H -118 V -15 V -15 V -15 V -15 H -10
WIRE2 0 177 8  0 0  45 11  H 25 V -15 H 41
WIRE2 0 162 10  0 0  48 15  H 49 V 15
WIRE2 255 87 9  0 0  49 14  H -169 V 15
WIRE2 255 102 7  0 0  47 11  H -92
WIRE2 255 12 12  0 0  43 18  H -169 V 15
WIRE2 0 42 13  0 0  43 18  H 192
WIRE2 0 222 12  0 0  48 18  H 48
WIRE2 255 237 13  0 0  46 15  H -101 V -15 V -15 H -107
WIRE2 255 57 8  0 0  48 10  H -105 V -15 V -15 V -15 V -15
WIRE2 0 192 7  0 0  48 10  H 78 V 15 V 15 V 15 H 10
WIRE2 0 72 13  0 0  47 17  H 68 V 15 V 15 V 15 V 15
WIRE2 0 27 9  0 0  45 13  H 73 V -15
WIRE2 0 12 13  0 0  46 17  H 25 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 181: manhattan_eval_00144

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00144.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00144_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6210 |
| DICE | 0.7662 |
| BOUNDARY_F1 | 0.7510 |
| SKELETON_F1 | 0.6613 |
| ASSD | 2.1108 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 12  0 0  0 0  H -103 V -12 V -12 H -152
WIRE2 255 192 13  0 0  0 0  H -255
WIRE2 255 180 13  0 0  45 15  H -37 V 12
WIRE2 255 120 12  0 0  48 18  H -167 V 12 H -86
WIRE2 255 228 8  0 0  49 10  H -61
WIRE2 0 132 7  0 0  49 11  H 222 V -12
WIRE2 255 144 9  0 0  44 13  H -44 V 12
WIRE2 0 168 12  0 0  0 0  H 255
WIRE2 0 240 13  0 0  0 0  H 255
WIRE2 0 24 7  0 0  0 0  H 255
WIRE2 0 36 7  0 0  46 13  H 33 V -12 H 12
WIRE2 0 108 12  0 0  44 16  H 115 V 12 V 12 V 12 V 12
WIRE2 0 60 7  0 0  43 13  H 165 V 12
WIRE2 0 204 11  0 0  47 16  H 233 V -12
WIRE2 255 84 7  0 0  46 10  H -222 V 12 V 12 V 12 V 12
WIRE2 0 48 11  0 0  48 14  H 186 V 12
WIRE2 255 216 12  0 0  44 18  H -129
WIRE2 255 72 13  0 0  47 17  H -26 V 12
WIRE2 255 96 7  0 0  42 10  H -13
WIRE2 255 12 9  0 0  46 12  H -186 V 12
```
</details>

---

### Sample 182: manhattan_eval_00145

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00145.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00145_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5787 |
| DICE | 0.7331 |
| BOUNDARY_F1 | 0.6938 |
| SKELETON_F1 | 0.5705 |
| ASSD | 2.8230 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 0  49 13  H -91 V 12
WIRE2 255 96 9  0 0  0 0  H -255
WIRE2 0 156 8  0 0  46 12  H 25 V 12 V 12 H 16
WIRE2 255 204 13  0 0  49 17  H -33 V 12
WIRE2 0 24 9  0 0  45 12  H 98 V -12
WIRE2 255 84 12  0 0  0 0  H -255
WIRE2 255 144 12  0 0  48 15  H -218 V -12
WIRE2 0 228 9  0 0  48 13  H 164 V -12
WIRE2 0 180 8  0 0  49 10  H 36
WIRE2 0 60 13  0 0  49 17  H 101 V 12
WIRE2 255 24 8  0 0  46 13  H -104 V 12 V 12 V 12 V 12
WIRE2 255 192 9  0 0  44 13  H -57
WIRE2 0 72 7  0 0  46 10  H 33 V 12
WIRE2 255 132 9  0 0  44 11  H -197 V 12
WIRE2 255 36 8  0 0  47 12  H -41
WIRE2 0 108 11  0 0  45 16  H 25 V -12
WIRE2 0 48 8  0 0  48 12  H 25 V 12
WIRE2 255 168 8  0 0  46 10  H -195
WIRE2 0 120 10  0 0  46 14  H 25 V -12
WIRE2 0 216 7  0 0  48 10  H 76 V -12 V -12 V -12 V -12 H 13
WIRE2 0 92 10  0 0  49 15  H 18
```
</details>

---

### Sample 183: manhattan_eval_00146

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00146.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00146_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5149 |
| DICE | 0.6798 |
| BOUNDARY_F1 | 0.4780 |
| SKELETON_F1 | 0.4088 |
| ASSD | 3.1379 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 240 11  0 0  46 15  H 174 V -21 V -21 V -21 H 33
WIRE2 0 117 10  0 0  47 13  H 161
WIRE2 255 201 9  0 0  45 14  H -36 V -21 H -14
WIRE2 0 138 13  0 0  47 17  H 48 V 21
WIRE2 255 87 10  0 0  0 0  H -255
WIRE2 255 159 12  0 0  46 18  H -133 V 21
WIRE2 0 12 10  0 0  45 14  H 118
WIRE2 0 222 7  0 0  45 11  H 49 V -21
WIRE2 0 180 10  0 0  47 12  H 45
WIRE2 255 27 11  0 0  0 0  H -255
WIRE2 0 66 11  0 0  46 16  H 48
WIRE2 255 54 8  0 0  46 14  H -135 V 21 V 21 V 21 H -65
WIRE2 255 162 9  0 0  43 14  H -46
WIRE2 0 102 7  0 0  48 10  H 35 V 21
```
</details>

---

### Sample 184: manhattan_eval_00147

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00147.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00147_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5149 |
| DICE | 0.6798 |
| BOUNDARY_F1 | 0.5340 |
| SKELETON_F1 | 0.4522 |
| ASSD | 2.9991 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 222 9  0 0  0 0  H -255
WIRE2 255 162 12  0 0  48 15  H -37 V 15
WIRE2 0 27 9  0 0  49 13  H 108 V -15 H 146
WIRE2 0 102 11  0 0  47 15  H 78 V 15 V 15 V 15 H 12
WIRE2 0 117 7  0 0  44 10  H 25 V -15
WIRE2 255 72 9  0 0  49 14  H -25 V 15
WIRE2 255 132 12  0 0  45 15  H -162 V -15
WIRE2 0 192 10  0 0  47 13  H 25 V -15
WIRE2 255 147 10  0 0  43 13  H -62 V -15 V -15 V -15 V -15 H -154
WIRE2 0 42 12  0 0  45 18  H 219 V 15
WIRE2 255 177 8  0 0  45 10  H -25 V -15
WIRE2 0 237 9  0 0  44 12  H 59
WIRE2 255 12 8  0 0  49 11  H -25 V 15 V 15 V 15 V 15
WIRE2 0 207 13  0 0  49 18  H 124 V -15
WIRE2 255 87 13  0 0  47 16  H -15 V 15 H -17
WIRE2 0 147 7  0 0  46 12  H 123 V 15
WIRE2 0 57 9  0 0  48 12  H 107 V 15
WIRE2 255 117 12  0 0  44 15  H -17
WIRE2 0 24 8  0 0  45 11  H 71 V -15 H 15
```
</details>

---

### Sample 185: manhattan_eval_00148

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00148.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00148_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4018 |
| DICE | 0.5733 |
| BOUNDARY_F1 | 0.4776 |
| SKELETON_F1 | 0.3106 |
| ASSD | 3.8675 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 138 13  0 0  0 0  H 142 V 15 H 113
WIRE2 255 177 9  0 0  40 12  H -91 V 15
WIRE2 255 207 13  0 0  48 19  H -29 V 15
WIRE2 255 192 11  0 0  49 14  H -25 V -15
WIRE2 0 12 13  0 0  43 16  H 190 V 15
WIRE2 255 117 11  0 0  44 14  H -89 V -15
WIRE2 0 222 12  0 0  44 15  H 84 V -15
WIRE2 255 102 10  0 0  45 14  H -253
WIRE2 0 147 12  0 0  48 15  H 49 V 15
WIRE2 255 237 8  0 0  47 12  H -131 V -15
WIRE2 255 123 12  0 0  44 18  H -74 V -15
WIRE2 255 162 9  0 0  43 12  H -87 V -15 V -15 H -90
WIRE2 255 42 8  0 0  49 10  H -77 V -15
WIRE2 0 117 12  0 0  47 18  H 134 V -15
WIRE2 0 87 8  0 0  45 13  H 153
WIRE2 0 72 8  0 0  43 13  H 160
WIRE2 255 27 7  0 0  49 11  H -62
WIRE2 255 57 8  0 0  45 11  H -103
```
</details>

---

### Sample 186: manhattan_eval_00149

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00149.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00149_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7381 |
| DICE | 0.8493 |
| BOUNDARY_F1 | 0.6899 |
| SKELETON_F1 | 0.4617 |
| ASSD | 2.5495 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 156 8  0 0  0 0  H 255
WIRE2 255 204 9  0 0  44 13  H -66 V -12
WIRE2 0 180 8  0 0  0 0  H 255
WIRE2 0 168 13  0 0  0 0  H 255
WIRE2 255 228 10  0 0  48 15  H -138
WIRE2 0 84 8  0 0  48 11  H 48
WIRE2 255 120 8  0 0  45 12  H -213
WIRE2 0 144 11  0 0  45 15  H 215 V -12 H 30
WIRE2 255 192 7  0 0  45 10  H -240
WIRE2 0 24 12  0 0  49 15  H 105 V 12
WIRE2 0 12 8  0 0  44 11  H 122
WIRE2 0 108 12  0 0  49 18  H 254
WIRE2 255 132 10  0 0  44 16  H -30
WIRE2 255 216 11  0 0  47 15  H -222 V -12
WIRE2 0 96 12  0 0  47 17  H 152 V 12
WIRE2 0 36 9  0 0  0 0  H 255
WIRE2 0 48 13  0 0  47 16  H 78
WIRE2 255 60 13  0 0  47 16  H -27 V -12 H -122
WIRE2 255 72 12  0 0  44 16  H -29 V -12
WIRE2 0 138 7  0 0  46 11  H 114
WIRE2 255 12 8  0 0  46 13  H -128 V -12
```
</details>

---

### Sample 187: manhattan_eval_00150

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00150.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00150_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5124 |
| DICE | 0.6776 |
| BOUNDARY_F1 | 0.6009 |
| SKELETON_F1 | 0.5326 |
| ASSD | 3.4848 |
| HD95 | 22.0567 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 202 13  0 0  0 0  H -255
WIRE2 0 180 7  0 0  47 11  H 182 V 19
WIRE2 255 240 10  0 0  49 13  H -148 V -19 H -106
WIRE2 255 164 12  0 0  44 15  H -60 V -19
WIRE2 255 12 7  0 0  48 10  H -155 V 19 H -50
WIRE2 0 221 11  0 0  46 16  H 161 V 19 H 79
WIRE2 0 31 12  0 0  46 17  H 51 V -19
WIRE2 255 126 8  0 0  44 12  H -45
WIRE2 255 107 7  0 0  46 11  H -42 V 19
WIRE2 0 88 9  0 0  48 14  H 42 V -19
WIRE2 255 145 13  0 0  49 15  H -32 V -19 V -19 V -19 H -17
WIRE2 255 50 8  0 0  49 13  H -88 V 19 V 19 H -34
```
</details>

---

### Sample 188: manhattan_eval_00151

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00151.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00151_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3239 |
| DICE | 0.4893 |
| BOUNDARY_F1 | 0.4757 |
| SKELETON_F1 | 0.3091 |
| ASSD | 3.3606 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 10  0 0  43 12  H -222
WIRE2 255 145 7  0 0  47 11  H -204 V -17
WIRE2 255 182 11  0 0  43 16  H -65 V 17
WIRE2 255 199 11  0 0  49 15  H -26 V -17 V -17 V -17 V -17
WIRE2 255 233 9  0 0  0 0  H -255
WIRE2 0 80 9  0 0  0 0  H 255
WIRE2 0 131 11  0 0  43 15  H 25 V 17 H 19
WIRE2 255 63 10  0 0  48 14  H -25 V 17 V 17 V 17 V 17
WIRE2 255 216 10  0 0  0 0  H -255
WIRE2 255 97 10  0 0  44 12  H -167 V 17
WIRE2 255 114 9  0 0  48 13  H -105
WIRE2 0 168 9  0 0  44 12  H 85 V -17
WIRE2 0 29 8  0 0  45 11  H 167 V 17
WIRE2 255 46 12  0 0  45 15  H -25 V 17
```
</details>

---

### Sample 189: manhattan_eval_00152

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00152.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00152_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6545 |
| DICE | 0.7912 |
| BOUNDARY_F1 | 0.8129 |
| SKELETON_F1 | 0.7766 |
| ASSD | 1.9600 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 164 10  0 0  0 0  H 255
WIRE2 255 148 10  0 0  45 12  H -138 V -17
WIRE2 255 12 13  0 0  46 16  H -75 V 17 V 17 V 17 V 17
WIRE2 255 97 11  0 0  44 15  H -118 V -17
WIRE2 0 131 13  0 0  46 16  H 92
WIRE2 0 114 11  0 0  0 0  H 255
WIRE2 0 29 8  0 0  44 13  H 157
WIRE2 0 216 11  0 0  47 14  H 121
WIRE2 0 46 9  0 0  45 14  H 104 V 17
WIRE2 255 182 8  0 0  47 10  H -108
WIRE2 255 80 13  0 0  45 15  H -78 V -17 V -17 H -36
WIRE2 0 233 12  0 0  46 15  H 55 V -17 V -17 V -17 V -17 H 35
WIRE2 255 199 8  0 0  0 0  H -255
```
</details>

---

### Sample 190: manhattan_eval_00153

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00153.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00153_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4059 |
| DICE | 0.5774 |
| BOUNDARY_F1 | 0.3331 |
| SKELETON_F1 | 0.2183 |
| ASSD | 4.4893 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 108 11  0 0  0 0  H -62 V 21 H -193
WIRE2 255 129 12  0 0  45 14  H -75
WIRE2 0 201 12  0 0  0 0  H 255
WIRE2 0 33 13  0 0  43 15  H 98
WIRE2 255 150 11  0 0  47 14  H -119 V -21 V -21 V -21 V -21
WIRE2 0 54 7  0 0  45 12  H 67
WIRE2 0 243 11  0 0  45 14  H 214 V -21
WIRE2 255 222 7  0 0  48 10  H -25 V -21
WIRE2 255 12 11  0 0  43 15  H -87 V 21
WIRE2 255 96 12  0 0  46 16  H -77 V 21
WIRE2 0 180 11  0 0  46 16  H 212 V 21
WIRE2 255 75 12  0 0  49 16  H -86
WIRE2 255 24 12  0 0  49 18  H -56
WIRE2 255 117 11  0 0  48 14  H -50
WIRE2 255 231 7  0 0  49 10  H -17
WIRE2 255 138 12  0 0  48 18  H -77
WIRE2 0 87 12  0 0  48 17  H 92
```
</details>

---

### Sample 191: manhattan_eval_00154

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00154.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00154_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5002 |
| DICE | 0.6668 |
| BOUNDARY_F1 | 0.5234 |
| SKELETON_F1 | 0.3839 |
| ASSD | 3.6583 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 13  0 0  46 16  H 35 V -16 V -16 H 212
WIRE2 0 108 11  0 0  0 0  H 255
WIRE2 0 28 9  0 0  0 0  H 255
WIRE2 0 140 13  0 0  48 16  H 97 V 16
WIRE2 0 12 12  0 0  0 0  H 255
WIRE2 255 124 7  0 0  0 0  H -255
WIRE2 255 188 8  0 0  47 10  H -40 V 16
WIRE2 0 220 11  0 0  42 14  H 31 V 16 H 44
WIRE2 0 76 8  0 0  47 13  H 53
WIRE2 255 84 12  0 0  49 17  H -201
WIRE2 0 172 11  0 0  47 17  H 45
WIRE2 255 60 9  0 0  49 14  H -40 V 16
WIRE2 0 44 7  0 0  43 12  H 88 V 16
WIRE2 0 236 13  0 0  46 17  H 68 V -16 V -16 V -16 V -16 H 164
WIRE2 0 156 9  0 0  47 12  H 50
WIRE2 0 196 11  0 0  49 14  H 25 V -16
WIRE2 0 212 12  0 0  45 17  H 29 V 16 H 20
```
</details>

---

### Sample 192: manhattan_eval_00155

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00155.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00155_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6663 |
| DICE | 0.7997 |
| BOUNDARY_F1 | 0.8256 |
| SKELETON_F1 | 0.7795 |
| ASSD | 1.8944 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 207 11  0 0  49 14  H 255
WIRE2 0 132 7  0 0  48 10  H 47
WIRE2 255 222 10  0 0  44 14  H -101 V -15 H -70
WIRE2 0 117 8  0 0  45 10  H 66 V 15
WIRE2 255 192 11  0 0  0 0  H -255
WIRE2 0 237 10  0 0  0 0  H 255
WIRE2 0 147 13  0 0  44 16  H 107 V -15
WIRE2 255 87 10  0 0  0 0  H -255
WIRE2 255 27 13  0 0  48 16  H -222 V 15 H -26
WIRE2 255 177 11  0 0  47 16  H -59 V 15
WIRE2 255 57 8  0 0  0 0  H -255
WIRE2 255 72 13  0 0  47 15  H -87 V 15
WIRE2 255 12 7  0 0  0 0  H -255
WIRE2 255 162 7  0 0  48 13  H -60 V 15
WIRE2 0 102 7  0 0  46 13  H 64 V 15
WIRE2 0 182 8  0 0  49 11  H 53 V -15
```
</details>

---

### Sample 193: manhattan_eval_00156

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00156.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00156_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5743 |
| DICE | 0.7296 |
| BOUNDARY_F1 | 0.6762 |
| SKELETON_F1 | 0.6720 |
| ASSD | 2.5015 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 164 12  0 0  46 14  H 60
WIRE2 0 220 13  0 0  46 18  H 149 V 21
WIRE2 255 116 13  0 0  49 17  H -235
WIRE2 255 181 11  0 0  43 15  H -31
WIRE2 0 12 9  0 0  43 14  H 204 V 21 H 47
WIRE2 255 90 12  0 0  47 18  H -155
WIRE2 0 33 10  0 0  45 16  H 50 V 21 H 96
WIRE2 255 243 11  0 0  49 17  H -56
WIRE2 0 75 13  0 0  48 17  H 139
WIRE2 255 202 7  0 0  49 13  H -32 V -21 V -21 V -21 V -21 H -221
WIRE2 255 54 12  0 0  44 18  H -75 V -21 H -124
WIRE2 255 138 8  0 0  0 0  H -255
```
</details>

---

### Sample 194: manhattan_eval_00157

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00157.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00157_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3478 |
| DICE | 0.5161 |
| BOUNDARY_F1 | 0.3311 |
| SKELETON_F1 | 0.2975 |
| ASSD | 4.2999 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 124 12  0 0  0 0  H 167 V -16 H 88
WIRE2 0 140 11  0 0  0 0  H 255
WIRE2 255 220 10  0 0  46 14  H -77 V 16
WIRE2 255 108 11  0 0  44 14  H -48 V -16 V -16 V -16 H -206
WIRE2 255 204 7  0 0  0 0  H -255
WIRE2 0 236 11  0 0  48 14  H 164
WIRE2 255 12 9  0 0  46 11  H -63 V 16
WIRE2 255 76 13  0 0  43 16  H -25 V -16 V -16 V -16 V -16
WIRE2 0 36 9  0 0  49 14  H 33 V 16
WIRE2 255 92 10  0 0  48 13  H -83 V 16 H -120
WIRE2 255 188 11  0 0  43 16  H -79
WIRE2 255 60 12  0 0  48 16  H -22
WIRE2 255 156 12  0 0  43 15  H -71
```
</details>

---

### Sample 195: manhattan_eval_00158

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00158.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00158_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6120 |
| DICE | 0.7593 |
| BOUNDARY_F1 | 0.7354 |
| SKELETON_F1 | 0.6957 |
| ASSD | 2.6461 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 233 13  0 0  0 0  H 200 V -17 H 55
WIRE2 0 182 11  0 0  46 13  H 197
WIRE2 0 114 9  0 0  44 12  H 60 V -17
WIRE2 255 63 7  0 0  47 11  H -173
WIRE2 0 12 13  0 0  43 18  H 59 V 17
WIRE2 0 97 10  0 0  45 15  H 29 V -17
WIRE2 0 199 8  0 0  49 11  H 212 V 17
WIRE2 0 165 12  0 0  46 17  H 180 V -17 V -17 V -17 V -17 H 12
WIRE2 0 131 13  0 0  44 16  H 45 V -17
WIRE2 255 46 9  0 0  48 11  H -132 V -17
WIRE2 0 29 10  0 0  49 15  H 26 V 17
WIRE2 0 216 13  0 0  44 18  H 147 V 17
WIRE2 0 80 11  0 0  45 13  H 41
WIRE2 255 148 7  0 0  45 10  H -52
```
</details>

---

### Sample 196: manhattan_eval_00159

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00159.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00159_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4520 |
| DICE | 0.6226 |
| BOUNDARY_F1 | 0.5186 |
| SKELETON_F1 | 0.3366 |
| ASSD | 3.4695 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 240 13  0 0  0 0  H -255
WIRE2 255 208 10  0 0  43 13  H -35 V -21 V -21 V -21 V -21 H -215
WIRE2 0 159 12  0 0  48 16  H 57 V -21
WIRE2 0 96 11  0 0  48 15  H 53 V 21
WIRE2 255 222 8  0 0  48 10  H -25 V -21 V -21 V -21 V -21 H -230
WIRE2 255 117 13  0 0  47 16  H -164
WIRE2 255 75 10  0 0  47 14  H -131 V -21
WIRE2 0 27 10  0 0  43 13  H 221 V 21 V 21 H 11
WIRE2 255 12 8  0 0  43 10  H -44 V 21
WIRE2 0 180 8  0 0  0 0  H 255
WIRE2 0 231 8  0 0  43 13  H 189
WIRE2 255 54 12  0 0  44 15  H -25
```
</details>

---

### Sample 197: manhattan_eval_00160

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00160.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00160_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5170 |
| DICE | 0.6816 |
| BOUNDARY_F1 | 0.4485 |
| SKELETON_F1 | 0.3028 |
| ASSD | 3.3297 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 108 12  0 0  0 0  H -255
WIRE2 0 236 11  0 0  0 0  H 255
WIRE2 0 220 8  0 0  44 12  H 61 V -16
WIRE2 0 12 12  0 0  45 15  H 77 V 16
WIRE2 255 188 13  0 0  48 17  H -93
WIRE2 0 76 11  0 0  44 14  H 85
WIRE2 0 92 11  0 0  45 17  H 195
WIRE2 0 172 10  0 0  47 15  H 123 V 16
WIRE2 255 204 10  0 0  46 14  H -70 V -16 V -16 H -15
WIRE2 255 124 10  0 0  47 15  H -128 V 16
WIRE2 255 28 11  0 0  46 15  H -146 V 16 V 16 H -108
WIRE2 255 156 12  0 0  46 17  H -80 V 16
WIRE2 255 140 10  0 0  47 12  H -110 V -16 H -11
WIRE2 0 60 12  0 0  46 15  H 61 V 16
WIRE2 0 196 8  0 0  47 12  H 81 V 16
WIRE2 255 44 11  0 0  44 16  H -25 V -16
WIRE2 255 216 11  0 0  45 15  H -157 V 16
WIRE2 255 112 12  0 0  47 16  H -144 V 16
WIRE2 0 84 7  0 0  49 13  H 84 V 16 H 12
WIRE2 255 138 9  0 0  0 0  H -255
WIRE2 0 36 8  0 0  43 10  H 48 V -16
```
</details>

---

### Sample 198: manhattan_eval_00161

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00161.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00161_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5583 |
| DICE | 0.7166 |
| BOUNDARY_F1 | 0.6585 |
| SKELETON_F1 | 0.5809 |
| ASSD | 2.8214 |
| HD95 | 18.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 240 9  0 0  46 11  H -115 V -21 V -21 H -77
WIRE2 0 12 11  0 0  44 15  H 164 V 21
WIRE2 0 117 7  0 0  0 0  H 255
WIRE2 255 180 10  0 0  45 12  H -54 V 21
WIRE2 0 138 8  0 0  43 13  H 175
WIRE2 0 75 8  0 0  46 14  H 91 V -21
WIRE2 0 201 12  0 0  44 17  H 59
WIRE2 0 222 9  0 0  47 11  H 226
WIRE2 255 159 13  0 0  45 18  H -128 V -21
WIRE2 0 33 9  0 0  47 11  H 131
WIRE2 255 96 10  0 0  49 16  H -130 V -21
WIRE2 0 54 7  0 0  43 11  H 46
WIRE2 0 102 12  0 0  46 15  H 253
```
</details>

---

### Sample 199: manhattan_eval_00162

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00162.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00162_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4240 |
| DICE | 0.5955 |
| BOUNDARY_F1 | 0.3473 |
| SKELETON_F1 | 0.2571 |
| ASSD | 3.9541 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 165 11  0 0  49 14  H -134 V 21
WIRE2 255 207 9  0 0  48 12  H -181
WIRE2 255 102 11  0 0  43 17  H -19 V -21
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 255 228 13  0 0  0 0  H -255
WIRE2 0 180 9  0 0  43 14  H 61 V 21
WIRE2 255 33 12  0 0  46 17  H -137
WIRE2 0 54 9  0 0  0 0  H 255
WIRE2 0 117 10  0 0  40 14  H 22 V -21
WIRE2 0 246 11  0 0  44 16  H 28 V -21 V -21 H 23
WIRE2 0 138 12  0 0  45 14  H 43 V -21
WIRE2 255 75 10  0 0  47 14  H -230 V 21 V 21 V 21 V 21
WIRE2 255 96 11  0 0  48 14  H -13 V -21
WIRE2 255 159 11  0 0  49 17  H -128 V 21
```
</details>

---

### Sample 200: manhattan_eval_00163

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00163.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00163_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5973 |
| DICE | 0.7479 |
| BOUNDARY_F1 | 0.6059 |
| SKELETON_F1 | 0.4220 |
| ASSD | 3.1169 |
| HD95 | 12.0768 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 120 8  0 0  46 12  H 56 V 12
WIRE2 0 204 9  0 0  45 11  H 126 V -12
WIRE2 0 72 11  0 0  47 13  H 79 V 12
WIRE2 255 144 11  0 0  0 0  H -255
WIRE2 255 180 12  0 0  46 16  H -165 V -12
WIRE2 255 156 11  0 0  0 0  H -255
WIRE2 255 108 9  0 0  44 12  H -104 V -12
WIRE2 255 12 9  0 0  47 11  H -67 V -12
WIRE2 255 216 7  0 0  43 11  H -181 V 12
WIRE2 255 96 12  0 0  49 16  H -234 V 12
WIRE2 255 84 10  0 0  46 15  H -142 V -12 V -12 V -12 V -12 H -52
WIRE2 0 24 8  0 0  44 12  H 53
WIRE2 255 192 8  0 0  47 10  H -127 V 12
WIRE2 255 228 10  0 0  47 13  H -40
WIRE2 255 60 8  0 0  0 0  H -255
WIRE2 0 36 9  0 0  48 11  H 90 V 12
WIRE2 0 132 7  0 0  48 10  H 26
WIRE2 255 168 9  0 0  48 12  H -189 V 12
WIRE2 255 112 8  0 0  43 13  H -144 V -12
WIRE2 0 48 8  0 0  49 12  H 90 V -12
WIRE2 255 240 9  0 0  43 14  H -36 V -12 H -14
```
</details>

---

### Sample 201: manhattan_eval_00164

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00164.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00164_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4538 |
| DICE | 0.6243 |
| BOUNDARY_F1 | 0.4370 |
| SKELETON_F1 | 0.2294 |
| ASSD | 3.7540 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 27 10  0 0  0 0  H -255
WIRE2 255 12 9  0 0  48 11  H -88
WIRE2 255 180 7  0 0  45 12  H -229 V -15 V -15 V -15 V -15 H -24
WIRE2 0 195 10  0 0  45 12  H 232
WIRE2 0 165 10  0 0  49 13  H 25
WIRE2 255 117 13  0 0  46 15  H -175
WIRE2 0 207 12  0 0  43 17  H 31 V -15
WIRE2 255 102 10  0 0  49 15  H -212 V -15 V -15 V -15 V -15
WIRE2 255 72 8  0 0  46 10  H -23 V 15 V 15 H -19
WIRE2 255 132 12  0 0  43 15  H -45
WIRE2 255 42 8  0 0  44 13  H -186
WIRE2 255 222 9  0 0  44 14  H -73 V 15
WIRE2 0 147 12  0 0  49 17  H 141 V 15
WIRE2 0 237 7  0 0  47 11  H 46 V -15
WIRE2 0 57 8  0 0  48 13  H 26 V 15
WIRE2 0 87 10  0 0  45 14  H 17 V -15 V -15 V -15 V -15
WIRE2 255 177 7  0 0  44 12  H -18 V -15
WIRE2 255 24 10  0 0  46 14  H -25 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 202: manhattan_eval_00165

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00165.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00165_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4050 |
| DICE | 0.5765 |
| BOUNDARY_F1 | 0.4402 |
| SKELETON_F1 | 0.2506 |
| ASSD | 3.5320 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 208 11  0 0  46 15  H 149
WIRE2 0 16 8  0 0  47 10  H 40 V 12
WIRE2 0 108 9  0 0  0 0  H 255
WIRE2 0 220 8  0 0  0 0  H 255
WIRE2 0 188 8  0 0  48 10  H 222 V -12
WIRE2 0 76 7  0 0  45 10  H 112 V 12
WIRE2 255 124 10  0 0  48 16  H -190
WIRE2 0 28 12  0 0  43 17  H 84 V 12
WIRE2 0 140 8  0 0  44 13  H 106 V 12
WIRE2 0 44 8  0 0  49 10  H 71
WIRE2 0 156 8  0 0  44 10  H 95 V -12
WIRE2 255 26 11  0 0  44 15  H -132 V -12
WIRE2 0 12 7  0 0  44 12  H 12
WIRE2 0 60 10  0 0  48 13  H 72
WIRE2 255 196 11  0 0  46 17  H -190 V 12
WIRE2 255 172 10  0 0  44 13  H -148
WIRE2 255 148 7  0 0  47 13  H -83
WIRE2 255 92 8  0 0  44 14  H -180
WIRE2 0 36 8  0 0  46 14  H 39
WIRE2 255 68 9  0 0  46 15  H -48 V 12
```
</details>

---

### Sample 203: manhattan_eval_00166

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00166.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00166_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3758 |
| DICE | 0.5463 |
| BOUNDARY_F1 | 0.3986 |
| SKELETON_F1 | 0.1760 |
| ASSD | 3.8369 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 8  0 0  45 13  H 204
WIRE2 0 156 11  0 0  49 14  H 250
WIRE2 0 204 12  0 0  45 14  H 148 V 24 H 58
WIRE2 0 228 11  0 0  48 14  H 105 V -24 V -24 H 138
WIRE2 0 132 9  0 0  46 13  H 162
WIRE2 0 84 7  0 0  49 12  H 189 V 24
WIRE2 0 24 11  0 0  46 14  H 253
WIRE2 0 60 12  0 0  0 0  H 255
WIRE2 0 180 8  0 0  44 11  H 42
WIRE2 0 108 13  0 0  45 18  H 168
WIRE2 255 240 13  0 0  47 17  H -124
WIRE2 255 168 11  0 0  48 14  H -148
WIRE2 0 36 11  0 0  45 16  H 25 V -24 H 186
WIRE2 255 144 10  0 0  49 14  H -51 V 24 H -84
```
</details>

---

### Sample 204: manhattan_eval_00167

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00167.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00167_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5936 |
| DICE | 0.7450 |
| BOUNDARY_F1 | 0.6936 |
| SKELETON_F1 | 0.7036 |
| ASSD | 2.6324 |
| HD95 | 16.0685 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 76 12  0 0  49 14  H 128 V -16 V -16 V -16 H 16
WIRE2 255 156 12  0 0  46 16  H -189 V -16
WIRE2 0 236 10  0 0  48 15  H 232 V -16
WIRE2 255 124 9  0 0  48 14  H -186 V -16
WIRE2 0 108 9  0 0  48 11  H 60
WIRE2 0 28 9  0 0  47 14  H 167 V -16
WIRE2 255 44 10  0 0  48 16  H -101
WIRE2 255 204 7  0 0  48 13  H -20 V 16
WIRE2 0 12 10  0 0  47 15  H 69 V 16
WIRE2 255 172 12  0 0  43 17  H -71 V 16 V 16 V 16 V 16 H -185
WIRE2 0 92 9  0 0  44 11  H 136 V -16
WIRE2 255 60 10  0 0  45 12  H -103
WIRE2 0 140 11  0 0  49 17  H 34 V 16
WIRE2 255 188 10  0 0  49 15  H -128 V 16
```
</details>

---

### Sample 205: manhattan_eval_00168

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00168.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00168_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4669 |
| DICE | 0.6366 |
| BOUNDARY_F1 | 0.4504 |
| SKELETON_F1 | 0.2641 |
| ASSD | 3.4699 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 102 7  0 0  40 10  H -110 V -15
WIRE2 255 222 12  0 0  45 15  H -219
WIRE2 255 27 8  0 0  44 14  H -209
WIRE2 255 117 11  0 0  49 17  H -14
WIRE2 255 12 8  0 0  48 12  H -226
WIRE2 255 177 10  0 0  44 14  H -106 V 15
WIRE2 0 162 8  0 0  48 12  H 216
WIRE2 255 132 13  0 0  44 16  H -48 V -15 H -73
WIRE2 255 87 7  0 0  44 13  H -17 V 15
WIRE2 0 147 8  0 0  47 14  H 177
WIRE2 255 192 11  0 0  49 14  H -215
WIRE2 0 207 13  0 0  44 16  H 174 V 15 H 16
WIRE2 255 237 13  0 0  43 16  H -77 V -15 H -129
WIRE2 255 72 10  0 0  45 13  H -217 V 15
WIRE2 0 57 11  0 0  0 0  H 255
WIRE2 255 42 11  0 0  46 15  H -88 V -15
WIRE2 0 21 8  0 0  46 11  H 28 V 15
WIRE2 0 197 11  0 0  45 16  H 124
WIRE2 0 132 11  0 0  45 16  H 138 V -15 H 114
WIRE2 0 62 11  0 0  48 13  H 25 V 15
WIRE2 0 47 8  0 0  46 13  H 50 V -15
```
</details>

---

### Sample 206: manhattan_eval_00169

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00169.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00169_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6640 |
| DICE | 0.7981 |
| BOUNDARY_F1 | 0.7493 |
| SKELETON_F1 | 0.7342 |
| ASSD | 2.4772 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 240 13  0 0  48 16  H 114 V -21 H 101
WIRE2 255 180 10  0 0  0 0  H -255
WIRE2 0 117 8  0 0  43 13  H 49
WIRE2 255 159 11  0 0  45 17  H -87 V -21 H -136
WIRE2 0 222 9  0 0  44 13  H 126
WIRE2 255 33 8  0 0  44 13  H -28 V 21 H -37
WIRE2 255 12 11  0 0  44 14  H -183
WIRE2 0 75 7  0 0  47 10  H 140 V -21 H 16
WIRE2 0 138 9  0 0  49 12  H 26 V -21
WIRE2 255 201 9  0 0  46 12  H -49 V 21 H -22
WIRE2 0 96 13  0 0  47 17  H 101 V 21 H 60
WIRE2 255 102 8  0 0  48 10  H -55
WIRE2 255 54 10  0 0  46 12  H -17
```
</details>

---

### Sample 207: manhattan_eval_00170

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00170.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00170_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7031 |
| DICE | 0.8257 |
| BOUNDARY_F1 | 0.6884 |
| SKELETON_F1 | 0.5127 |
| ASSD | 2.7571 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 216 11  0 0  0 0  H 84 V -12 H 171
WIRE2 0 228 8  0 0  49 11  H 83 V -12
WIRE2 0 192 10  0 0  0 0  H 255
WIRE2 0 168 13  0 0  0 0  H 255
WIRE2 255 120 7  0 0  44 12  H -188
WIRE2 0 12 11  0 0  0 0  H 255
WIRE2 255 48 12  0 0  43 15  H -159
WIRE2 0 132 8  0 0  0 0  H 255
WIRE2 0 96 8  0 0  49 12  H 255
WIRE2 255 24 12  0 0  48 18  H -132
WIRE2 255 144 12  0 0  46 17  H -81 V 12
WIRE2 0 60 11  0 0  45 17  H 111
WIRE2 255 72 9  0 0  48 14  H -122 V 12 H -126
WIRE2 255 156 12  0 0  42 18  H -73 V 12
WIRE2 255 108 7  0 0  48 11  H -147
WIRE2 0 180 13  0 0  44 16  H 84
WIRE2 0 204 12  0 0  47 17  H 40
WIRE2 0 138 10  0 0  44 15  H 111 V -12 V -12 V -12 H 135
WIRE2 0 84 12  0 0  45 15  H 64 V -12
WIRE2 0 36 12  0 0  48 15  H 129 V -12
WIRE2 255 240 12  0 0  44 15  H -22 V -12 V -12 V -12 V -12
```
</details>

---

### Sample 208: manhattan_eval_00171

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00171.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00171_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4489 |
| DICE | 0.6197 |
| BOUNDARY_F1 | 0.5004 |
| SKELETON_F1 | 0.4581 |
| ASSD | 2.8350 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 183 8  0 0  0 0  H -255
WIRE2 0 77 13  0 0  0 0  H 209 V 17 H 46
WIRE2 0 29 8  0 0  45 11  H 100 V 17
WIRE2 0 233 7  0 0  0 0  H 255
WIRE2 255 114 10  0 0  43 12  H -221 V -17 H -29
WIRE2 255 131 7  0 0  46 10  H -224
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 255 216 9  0 0  48 15  H -54 V -17 H -199
WIRE2 0 165 8  0 0  0 0  H 255
WIRE2 0 90 11  0 0  44 17  H 20
WIRE2 255 51 7  0 0  43 12  H -92 V -17 H -21
WIRE2 0 202 12  0 0  0 0  H 255
WIRE2 0 221 9  0 0  49 12  H 47 V -17 V -17 V -17 V -17
```
</details>

---

### Sample 209: manhattan_eval_00172

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00172.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00172_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5766 |
| DICE | 0.7314 |
| BOUNDARY_F1 | 0.4627 |
| SKELETON_F1 | 0.4034 |
| ASSD | 3.1185 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 220 11  0 0  0 0  H 255
WIRE2 255 194 13  0 0  43 15  H -121 V 14
WIRE2 255 180 10  0 0  0 0  H -255
WIRE2 0 208 8  0 0  43 10  H 32 V 14
WIRE2 255 26 8  0 0  0 0  H -255
WIRE2 0 138 9  0 0  45 12  H 64 V 14
WIRE2 0 124 8  0 0  47 10  H 126 V 14
WIRE2 0 68 11  0 0  44 15  H 58 V -14
WIRE2 0 12 11  0 0  45 14  H 97 V 14
WIRE2 0 152 12  0 0  0 0  H 255
WIRE2 0 166 10  0 0  47 13  H 41 V 14 H 198
WIRE2 0 110 11  0 0  45 15  H 190 V -14
WIRE2 255 40 12  0 0  46 16  H -171 V -14
WIRE2 255 236 10  0 0  43 13  H -77 V -14
WIRE2 0 54 9  0 0  44 14  H 75
WIRE2 255 96 12  0 0  44 18  H -255
WIRE2 0 102 12  0 0  46 18  H 235
WIRE2 0 178 10  0 0  43 14  H 31 V 14
WIRE2 255 82 7  0 0  45 13  H -37 V -14
```
</details>

---

### Sample 210: manhattan_eval_00173

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00173.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00173_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4164 |
| DICE | 0.5880 |
| BOUNDARY_F1 | 0.4643 |
| SKELETON_F1 | 0.3055 |
| ASSD | 3.4125 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 10  0 0  0 0  H -255
WIRE2 0 220 11  0 0  45 14  H 198 V 16
WIRE2 255 108 13  0 0  44 17  H -222 V -16 V -16 H -19
WIRE2 255 156 11  0 0  45 15  H -115
WIRE2 0 92 12  0 0  44 17  H 31 V -16
WIRE2 255 204 12  0 0  46 15  H -63
WIRE2 0 28 11  0 0  0 0  H 255
WIRE2 255 172 9  0 0  45 13  H -98 V 16
WIRE2 255 236 11  0 0  47 14  H -25 V -16 V -16 V -16 H -36
WIRE2 255 76 8  0 0  44 10  H -193 V 16
WIRE2 0 44 10  0 0  43 16  H 233 V -16 V -16 H 18
WIRE2 255 188 10  0 0  46 16  H -44 V 16
WIRE2 0 124 9  0 0  46 13  H 116 V 16
WIRE2 0 140 10  0 0  47 16  H 140
WIRE2 0 60 10  0 0  49 14  H 42
WIRE2 0 244 13  0 0  46 18  H 172 V -16 V -16 V -16 V -16 H 24
WIRE2 255 148 12  0 0  47 15  H -90 V -16 H -12
WIRE2 255 196 12  0 0  45 16  H -18
WIRE2 255 12 10  0 0  43 15  H -134
WIRE2 255 68 9  0 0  43 11  H -19 V -16
```
</details>

---

### Sample 211: manhattan_eval_00174

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00174.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00174_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6923 |
| DICE | 0.8182 |
| BOUNDARY_F1 | 0.7886 |
| SKELETON_F1 | 0.8120 |
| ASSD | 1.8225 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 159 8  0 0  0 0  H -255
WIRE2 255 222 12  0 0  46 16  H -150 V -15 V -15 V -15 V -15
WIRE2 0 237 7  0 0  45 12  H 69 V -15
WIRE2 255 177 10  0 0  0 0  H -255
WIRE2 255 147 11  0 0  45 14  H -78 V -15
WIRE2 255 12 8  0 0  45 11  H -52 V 15
WIRE2 0 27 7  0 0  0 0  H 255
WIRE2 255 117 9  0 0  40 13  H -125
WIRE2 0 42 11  0 0  47 15  H 133 V -15
WIRE2 255 192 13  0 0  0 0  H -107 V 15 H -148
WIRE2 255 132 12  0 0  49 15  H -92
WIRE2 255 72 8  0 0  45 13  H -32 V 15
WIRE2 255 57 12  0 0  0 0  H -255
WIRE2 255 102 11  0 0  0 0  H -255
WIRE2 255 87 11  0 0  43 17  H -27 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 212: manhattan_eval_00175

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00175.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00175_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3420 |
| DICE | 0.5097 |
| BOUNDARY_F1 | 0.5403 |
| SKELETON_F1 | 0.2094 |
| ASSD | 3.4022 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 117 7  0 0  48 11  H -159 V 15
WIRE2 0 102 7  0 0  48 10  H 169 V -15
WIRE2 255 87 7  0 0  46 10  H -108 V 15
WIRE2 0 177 12  0 0  43 17  H 25 V -15
WIRE2 255 207 9  0 0  0 0  H -255
WIRE2 255 222 9  0 0  0 0  H -255
WIRE2 255 192 10  0 0  0 0  H -255
WIRE2 255 162 11  0 0  47 14  H -45
WIRE2 0 132 11  0 0  43 14  H 25 V 15
WIRE2 255 42 8  0 0  46 13  H -162 V 15 V 15 V 15 H -78
WIRE2 255 12 11  0 0  45 17  H -217
WIRE2 0 147 8  0 0  43 13  H 25 V -15
WIRE2 255 237 10  0 0  0 0  H -255
WIRE2 255 72 8  0 0  47 11  H -58
WIRE2 0 27 12  0 0  45 16  H 110
WIRE2 255 57 12  0 0  46 18  H -109
```
</details>

---

### Sample 213: manhattan_eval_00176

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00176.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00176_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6474 |
| DICE | 0.7860 |
| BOUNDARY_F1 | 0.7105 |
| SKELETON_F1 | 0.7216 |
| ASSD | 2.1991 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 240 13  0 0  0 0  H 159 V -21 H 96
WIRE2 255 222 11  0 0  0 0  H -255
WIRE2 255 159 9  0 0  48 11  H -198 V -21
WIRE2 0 201 8  0 0  47 13  H 165
WIRE2 255 138 13  0 0  46 19  H -83
WIRE2 0 54 8  0 0  0 0  H 255
WIRE2 0 12 11  0 0  47 16  H 115 V 21 V 21 V 21 H 41
WIRE2 255 117 12  0 0  43 17  H -71 V -21
WIRE2 255 33 9  0 0  46 14  H -68 V -21
WIRE2 0 75 11  0 0  44 17  H 73 V 21 V 21 H 52
WIRE2 255 96 12  0 0  49 18  H -56
WIRE2 255 180 7  0 0  48 10  H -93 V 21 H -21
```
</details>

---

### Sample 214: manhattan_eval_00177

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00177.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00177_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4860 |
| DICE | 0.6541 |
| BOUNDARY_F1 | 0.6361 |
| SKELETON_F1 | 0.4967 |
| ASSD | 2.7164 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 152 8  0 0  48 10  H -44
WIRE2 0 180 7  0 0  0 0  H 255
WIRE2 0 204 8  0 0  47 12  H 180
WIRE2 0 164 11  0 0  43 15  H 157
WIRE2 255 108 13  0 0  44 18  H -138 V 16 V 16 H -114
WIRE2 255 124 9  0 0  44 14  H -69
WIRE2 0 220 10  0 0  0 0  H 255
WIRE2 255 28 11  0 0  42 15  H -57 V -16 H -92
WIRE2 255 12 9  0 0  46 13  H -18 V 16 H -204
WIRE2 0 176 7  0 0  44 10  H 25 V -16 H 107
WIRE2 0 60 9  0 0  49 11  H 232
WIRE2 255 76 7  0 0  46 12  H -105
WIRE2 0 92 9  0 0  48 11  H 33 V -16 V -16 H 16
WIRE2 0 236 8  0 0  44 12  H 223 V -16 H 15
WIRE2 0 44 12  0 0  45 15  H 29 V -16 V -16 H 34
WIRE2 0 140 11  0 0  49 14  H 107
WIRE2 0 28 9  0 0  45 11  H 43 V -16
WIRE2 255 196 8  0 0  43 11  H -206
```
</details>

---

### Sample 215: manhattan_eval_00178

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00178.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00178_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5605 |
| DICE | 0.7183 |
| BOUNDARY_F1 | 0.7320 |
| SKELETON_F1 | 0.7105 |
| ASSD | 2.2729 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 204 9  0 0  49 11  H 233 V -16
WIRE2 0 188 7  0 0  49 12  H 108
WIRE2 0 156 10  0 0  0 0  H 255
WIRE2 0 12 10  0 0  47 15  H 120 V 16
WIRE2 255 108 7  0 0  43 11  H -41 V -16 V -16 V -16 V -16
WIRE2 255 124 9  0 0  45 14  H -85 V 16
WIRE2 255 44 8  0 0  48 14  H -37 V -16
WIRE2 0 220 8  0 0  43 14  H 182 V 16
WIRE2 0 60 12  0 0  0 0  H 255
WIRE2 0 236 8  0 0  47 14  H 159 V -16
WIRE2 255 172 8  0 0  0 0  H -255
WIRE2 0 76 9  0 0  49 13  H 194 V 16
WIRE2 0 140 9  0 0  45 13  H 79 V -16
WIRE2 0 28 7  0 0  49 10  H 37 V 16 V 16 H 133
WIRE2 0 92 9  0 0  44 12  H 148
```
</details>

---

### Sample 216: manhattan_eval_00179

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00179.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00179_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4519 |
| DICE | 0.6225 |
| BOUNDARY_F1 | 0.5497 |
| SKELETON_F1 | 0.2841 |
| ASSD | 2.6392 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 181 8  0 0  46 13  H -155 V -17
WIRE2 0 199 8  0 0  46 12  H 35 V -17
WIRE2 0 233 12  0 0  0 0  H 255
WIRE2 0 12 12  0 0  0 0  H 255
WIRE2 0 114 8  0 0  44 12  H 60 V -17 V -17 H 10
WIRE2 0 216 8  0 0  45 10  H 190 V 17
WIRE2 255 131 10  0 0  44 16  H -134
WIRE2 255 29 11  0 0  46 17  H -133
WIRE2 0 165 11  0 0  44 15  H 31 V -17
WIRE2 255 63 13  0 0  0 0  H -255
WIRE2 255 148 8  0 0  48 12  H -58 V 17
WIRE2 255 80 8  0 0  0 0  H -255
WIRE2 255 97 8  0 0  43 12  H -167
WIRE2 0 46 9  0 0  47 14  H 228
WIRE2 255 182 7  0 0  49 10  H -88
WIRE2 255 207 8  0 0  47 10  H -223 V -17
```
</details>

---

### Sample 217: manhattan_eval_00180

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00180.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00180_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4411 |
| DICE | 0.6122 |
| BOUNDARY_F1 | 0.5554 |
| SKELETON_F1 | 0.3505 |
| ASSD | 3.1078 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 152 7  0 0  44 10  H 208 V 17
WIRE2 0 114 10  0 0  49 16  H 58 V 17 V 17 H 107
WIRE2 0 131 8  0 0  49 13  H 72
WIRE2 255 216 11  0 0  43 16  H -184
WIRE2 255 63 10  0 0  48 15  H -32 V -17
WIRE2 0 29 11  0 0  43 14  H 202 V -17
WIRE2 0 233 11  0 0  45 16  H 193 V 17 H 61
WIRE2 255 80 13  0 0  49 18  H -165 V -17
WIRE2 0 182 9  0 0  46 12  H 32 V 17
WIRE2 0 97 11  0 0  0 0  H 255
WIRE2 0 165 9  0 0  49 12  H 151 V 17
WIRE2 255 46 10  0 0  45 13  H -95 V 17 H -44
WIRE2 255 12 9  0 0  47 14  H -25 V 17 H -12
WIRE2 255 148 12  0 0  46 16  H -151
WIRE2 0 199 10  0 0  47 14  H 67
WIRE2 0 12 11  0 0  46 16  H 34 V 17 V 17 H 15
WIRE2 0 207 11  0 0  47 14  H 58
WIRE2 0 50 12  0 0  45 17  H 33 V -17 V -17 H 114
```
</details>

---

### Sample 218: manhattan_eval_00181

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00181.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00181_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6223 |
| DICE | 0.7672 |
| BOUNDARY_F1 | 0.7223 |
| SKELETON_F1 | 0.6970 |
| ASSD | 2.5443 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 11  0 0  45 15  H -236
WIRE2 255 168 11  0 0  0 0  H -255
WIRE2 255 204 7  0 0  47 13  H -131
WIRE2 0 236 13  0 0  43 17  H 126 V -16
WIRE2 0 44 10  0 0  49 15  H 141
WIRE2 255 92 9  0 0  45 11  H -149 V -16 V -16 H -102
WIRE2 255 60 13  0 0  47 18  H -195 V 16 H -31
WIRE2 255 188 10  0 0  45 13  H -100 V 16
WIRE2 255 220 9  0 0  44 14  H -81 V 16
WIRE2 0 76 12  0 0  44 15  H 35 V 16
WIRE2 0 156 10  0 0  43 14  H 172
WIRE2 0 140 8  0 0  47 11  H 142 V 16
WIRE2 0 28 12  0 0  49 17  H 143 V 16
WIRE2 255 108 12  0 0  44 15  H -123 V -16
WIRE2 255 124 7  0 0  49 10  H -245
WIRE2 255 172 9  0 0  48 14  H -104 V 16
```
</details>

---

### Sample 219: manhattan_eval_00182

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00182.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00182_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6827 |
| DICE | 0.8115 |
| BOUNDARY_F1 | 0.7184 |
| SKELETON_F1 | 0.5583 |
| ASSD | 2.2179 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 116 10  0 0  0 0  H 255
WIRE2 0 180 9  0 0  44 11  H 101 V 12
WIRE2 0 108 7  0 0  0 0  H 255
WIRE2 255 204 9  0 0  0 0  H -255
WIRE2 0 60 12  0 0  0 0  H 255
WIRE2 0 216 11  0 0  0 0  H 255
WIRE2 0 156 13  0 0  46 17  H 118
WIRE2 255 124 11  0 0  49 15  H -60 V 12 V 12 H -54
WIRE2 0 24 7  0 0  0 0  H 160 V -12 H 95
WIRE2 0 168 10  0 0  49 16  H 135
WIRE2 0 144 13  0 0  48 16  H 99 V 12 V 12 H 104
WIRE2 0 72 8  0 0  44 10  H 183 V 12
WIRE2 0 36 12  0 0  46 18  H 151 V -12
WIRE2 255 96 10  0 0  48 13  H -41
WIRE2 0 12 7  0 0  45 10  H 113
WIRE2 0 192 7  0 0  43 10  H 41
WIRE2 255 48 8  0 0  49 13  H -25 V 12 H -19
WIRE2 255 228 11  0 0  43 15  H -133
WIRE2 0 84 12  0 0  47 15  H 172 V 12
WIRE2 255 132 10  0 0  49 16  H -42
```
</details>

---

### Sample 220: manhattan_eval_00183

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00183.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00183_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6123 |
| DICE | 0.7595 |
| BOUNDARY_F1 | 0.5081 |
| SKELETON_F1 | 0.4423 |
| ASSD | 2.6228 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 116 12  0 0  0 0  H -255
WIRE2 255 102 12  0 0  0 0  H -255
WIRE2 255 204 8  0 0  0 0  H -255
WIRE2 255 152 7  0 0  0 0  H -255
WIRE2 0 190 7  0 0  0 0  H 255
WIRE2 255 182 7  0 0  49 11  H -254
WIRE2 0 124 8  0 0  48 10  H 78 V 14 V 14 V 14 V 14
WIRE2 0 26 9  0 0  48 13  H 47
WIRE2 0 12 10  0 0  0 0  H 255
WIRE2 0 222 9  0 0  0 0  H 255
WIRE2 0 138 13  0 0  43 17  H 35 V -14
WIRE2 0 236 13  0 0  45 18  H 161
WIRE2 0 96 9  0 0  47 14  H 236
WIRE2 255 54 8  0 0  47 12  H -170 V 14
WIRE2 255 80 10  0 0  48 15  H -144
WIRE2 0 68 13  0 0  48 17  H 54 V -14
WIRE2 0 40 11  0 0  45 13  H 45 V -14 V -14 H 54
WIRE2 0 166 13  0 0  0 0  H 255
WIRE2 255 216 8  0 0  0 0  H -255
WIRE2 255 170 11  0 0  48 16  H -254
WIRE2 0 16 11  0 0  44 13  H 40
```
</details>

---

### Sample 221: manhattan_eval_00184

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00184.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00184_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5120 |
| DICE | 0.6773 |
| BOUNDARY_F1 | 0.5484 |
| SKELETON_F1 | 0.3930 |
| ASSD | 3.0915 |
| HD95 | 12.5059 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 194 9  0 0  0 0  H 255
WIRE2 255 220 8  0 0  40 11  H -45 V -14
WIRE2 0 180 9  0 0  0 0  H 255
WIRE2 0 26 13  0 0  48 16  H 102 V -14
WIRE2 255 166 9  0 0  45 11  H -164 V 14
WIRE2 0 138 11  0 0  48 15  H 207
WIRE2 255 124 13  0 0  48 16  H -36
WIRE2 255 152 11  0 0  0 0  H -255
WIRE2 255 54 12  0 0  49 17  H -156 V -14
WIRE2 255 12 11  0 0  49 16  H -112
WIRE2 255 68 9  0 0  48 14  H -175 V 14 V 14 H -60
WIRE2 0 110 7  0 0  44 11  H 63 V 14
WIRE2 255 40 11  0 0  48 15  H -137 V -14
WIRE2 255 82 9  0 0  47 11  H -158
WIRE2 255 236 11  0 0  46 17  H -90 V -14
WIRE2 0 96 8  0 0  45 14  H 44
WIRE2 255 208 8  0 0  0 0  H -255
WIRE2 255 28 12  0 0  49 15  H -103 V -14
WIRE2 0 102 7  0 0  43 10  H 63 V 14
WIRE2 255 116 13  0 0  47 15  H -25
```
</details>

---

### Sample 222: manhattan_eval_00185

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00185.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00185_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6010 |
| DICE | 0.7508 |
| BOUNDARY_F1 | 0.7169 |
| SKELETON_F1 | 0.7044 |
| ASSD | 2.3915 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 7  0 0  48 11  H 154 V 21
WIRE2 255 201 10  0 0  44 14  H -108 V 21 H -146
WIRE2 255 222 13  0 0  48 15  H -75 V 21 H -106
WIRE2 0 180 11  0 0  0 0  H 255
WIRE2 255 33 12  0 0  48 16  H -157 V -21
WIRE2 0 159 8  0 0  45 13  H 107
WIRE2 0 12 13  0 0  45 18  H 34 V 21 H 31
WIRE2 0 75 13  0 0  46 19  H 27 V -21
WIRE2 0 96 13  0 0  49 18  H 47 V -21 H 17
WIRE2 255 138 12  0 0  48 15  H -68 V 21 H -68
WIRE2 255 243 7  0 0  45 10  H -134
WIRE2 0 54 10  0 0  0 0  H 255
```
</details>

---

### Sample 223: manhattan_eval_00186

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00186.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00186_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4660 |
| DICE | 0.6358 |
| BOUNDARY_F1 | 0.5623 |
| SKELETON_F1 | 0.5245 |
| ASSD | 3.6963 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 12  0 0  0 0  H 255
WIRE2 255 69 7  0 0  49 10  H -79 V -19
WIRE2 255 240 10  0 0  45 13  H -211 V -19 V -19 V -19 H -39
WIRE2 255 88 9  0 0  42 12  H -137 V 19
WIRE2 0 202 11  0 0  48 16  H 48 V 19
WIRE2 0 50 11  0 0  47 16  H 81 V 19
WIRE2 0 126 11  0 0  45 16  H 134
WIRE2 255 221 11  0 0  47 16  H -34 V -19 V -19 V -19 H -113
WIRE2 0 164 13  0 0  45 15  H 54
WIRE2 0 31 10  0 0  47 12  H 99
WIRE2 0 145 12  0 0  43 15  H 149
WIRE2 255 183 13  0 0  47 17  H -166 V -19 V -19 H -10
WIRE2 255 12 12  0 0  49 15  H -66 V 19
```
</details>

---

### Sample 224: manhattan_eval_00187

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00187.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00187_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4554 |
| DICE | 0.6258 |
| BOUNDARY_F1 | 0.5169 |
| SKELETON_F1 | 0.3660 |
| ASSD | 2.6913 |
| HD95 | 7.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 44 12  0 0  0 0  H -216 V 16 V 16 H -39
WIRE2 0 236 13  0 0  45 15  H 226 V -16 V -16 V -16 H 16
WIRE2 255 140 8  0 0  47 13  H -240
WIRE2 255 28 7  0 0  47 10  H -100
WIRE2 255 108 8  0 0  0 0  H -255
WIRE2 255 124 7  0 0  47 11  H -96 V -16
WIRE2 0 188 12  0 0  48 17  H 55 V 16 H 41
WIRE2 0 12 7  0 0  0 0  H 255
WIRE2 0 204 8  0 0  49 14  H 41
WIRE2 255 172 8  0 0  44 12  H -114 V 16 V 16 H -10
WIRE2 255 92 12  0 0  0 0  H -255
WIRE2 0 156 7  0 0  43 10  H 217 V -16
WIRE2 255 220 7  0 0  0 0  H -255
WIRE2 255 196 12  0 0  45 15  H -15
WIRE2 255 60 10  0 0  46 13  H -189 V 16 V 16 V 16 V 16
```
</details>

---

### Sample 225: manhattan_eval_00188

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00188.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00188_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5770 |
| DICE | 0.7318 |
| BOUNDARY_F1 | 0.6392 |
| SKELETON_F1 | 0.5521 |
| ASSD | 2.8094 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 144 10  0 0  0 0  H -68 V -12 H -187
WIRE2 0 120 7  0 0  45 11  H 110
WIRE2 255 12 10  0 0  0 0  H -255
WIRE2 255 228 10  0 0  48 14  H -71 V -12 V -12 H -91
WIRE2 255 168 10  0 0  46 16  H -63 V -12
WIRE2 0 24 10  0 0  48 16  H 160 V 12
WIRE2 0 192 8  0 0  0 0  H 255
WIRE2 0 36 7  0 0  45 11  H 57
WIRE2 255 180 8  0 0  48 13  H -20 V 12 H -14
WIRE2 0 156 9  0 0  44 14  H 98 V 12
WIRE2 0 132 9  0 0  48 14  H 177 V 12
WIRE2 0 72 10  0 0  46 15  H 61 V 12
WIRE2 0 108 11  0 0  46 15  H 38 V -12
WIRE2 0 60 10  0 0  0 0  H 255
WIRE2 255 48 11  0 0  49 14  H -125 V 12
WIRE2 0 96 11  0 0  46 16  H 32 V 12
WIRE2 255 204 9  0 0  48 13  H -97 V -12
WIRE2 255 108 11  0 0  47 15  H -163 V -12
WIRE2 255 84 11  0 0  49 17  H -203 V -12
WIRE2 255 132 9  0 0  48 11  H -61
WIRE2 255 216 11  0 0  49 15  H -49
WIRE2 0 240 7  0 0  48 11  H 44
WIRE2 0 12 8  0 0  49 12  H 57 V 12
WIRE2 255 116 10  0 0  45 16  H -77 V -12 V -12 H -12
```
</details>

---

### Sample 226: manhattan_eval_00189

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00189.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00189_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4858 |
| DICE | 0.6539 |
| BOUNDARY_F1 | 0.4406 |
| SKELETON_F1 | 0.3007 |
| ASSD | 3.5741 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 8  0 0  49 13  H -223 V -12 V -12 H -26
WIRE2 0 156 7  0 0  47 10  H 178 V 12 V 12 V 12 V 12
WIRE2 0 228 11  0 0  45 16  H 25 V -12
WIRE2 255 60 11  0 0  48 15  H -29 V 12
WIRE2 0 24 12  0 0  47 14  H 106 V 12 V 12 H 121
WIRE2 255 108 12  0 0  43 16  H -40
WIRE2 0 12 12  0 0  49 17  H 112 V 12 V 12 H 98
WIRE2 0 120 9  0 0  0 0  H 255
WIRE2 0 192 13  0 0  46 15  H 18
WIRE2 255 144 11  0 0  49 14  H -175 V 12
WIRE2 0 168 13  0 0  0 0  H 255
WIRE2 255 12 8  0 0  48 12  H -68
WIRE2 255 180 11  0 0  49 14  H -165
WIRE2 0 48 12  0 0  45 17  H 57 V 12 V 12 V 12 V 12
WIRE2 255 132 10  0 0  43 14  H -124
WIRE2 0 216 9  0 0  48 14  H 18 V 12
WIRE2 0 96 8  0 0  43 10  H 232
WIRE2 255 36 12  0 0  48 18  H -34
WIRE2 0 72 9  0 0  43 12  H 181
```
</details>

---

### Sample 227: manhattan_eval_00190

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00190.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00190_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3968 |
| DICE | 0.5682 |
| BOUNDARY_F1 | 0.4233 |
| SKELETON_F1 | 0.3145 |
| ASSD | 4.4632 |
| HD95 | 21.3822 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 9  0 0  45 12  H 156 V -15
WIRE2 0 207 8  0 0  46 10  H 30 V 15
WIRE2 255 237 12  0 0  45 16  H -66 V -15
WIRE2 0 87 10  0 0  44 15  H 154 V 15 V 15 H 19
WIRE2 255 177 10  0 0  45 13  H -119 V 15
WIRE2 255 162 10  0 0  44 14  H -194 V -15 V -15 V -15 H -12
WIRE2 255 42 12  0 0  48 15  H -207 V 15
WIRE2 0 27 10  0 0  43 15  H 48 V 15
WIRE2 255 102 12  0 0  44 17  H -45
WIRE2 255 132 8  0 0  43 12  H -49 V 15
WIRE2 255 12 11  0 0  48 13  H -101 V 15
WIRE2 0 132 13  0 0  48 17  H 53 V 15
WIRE2 255 192 8  0 0  45 12  H -22 V -15
WIRE2 255 147 8  0 0  43 11  H -25 V -15
WIRE2 255 222 7  0 0  46 10  H -28 V -15
```
</details>

---

### Sample 228: manhattan_eval_00191

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00191.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00191_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4282 |
| DICE | 0.5996 |
| BOUNDARY_F1 | 0.5635 |
| SKELETON_F1 | 0.3607 |
| ASSD | 2.6752 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 117 7  0 0  45 10  H -170
WIRE2 255 216 9  0 0  44 14  H -198 V -15 V -15 V -15 V -15
WIRE2 255 162 10  0 0  0 0  H -255
WIRE2 255 192 13  0 0  47 16  H -158
WIRE2 255 27 9  0 0  48 11  H -226
WIRE2 255 177 7  0 0  0 0  H -255
WIRE2 0 42 9  0 0  44 14  H 211 V 15 H 35
WIRE2 255 72 8  0 0  0 0  H -255
WIRE2 255 102 7  0 0  44 13  H -158
WIRE2 0 12 10  0 0  0 0  H 255
WIRE2 0 132 11  0 0  0 0  H 255
WIRE2 255 207 11  0 0  48 17  H -125
WIRE2 0 87 8  0 0  43 11  H 135
WIRE2 255 147 12  0 0  49 17  H -150
WIRE2 0 237 12  0 0  46 17  H 185 V -15
WIRE2 255 57 9  0 0  48 12  H -231
```
</details>

---

### Sample 229: manhattan_eval_00192

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00192.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00192_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5276 |
| DICE | 0.6907 |
| BOUNDARY_F1 | 0.6769 |
| SKELETON_F1 | 0.5932 |
| ASSD | 2.7609 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 216 9  0 0  0 0  H 156 V -19 V -19 V -19 V -19 H 50
WIRE2 0 183 9  0 0  0 0  H 255
WIRE2 255 126 13  0 0  0 0  H -255
WIRE2 255 69 10  0 0  43 15  H -62 V 19
WIRE2 0 231 8  0 0  0 0  H 255
WIRE2 255 50 12  0 0  45 16  H -98
WIRE2 0 12 8  0 0  43 12  H 254 V 19
WIRE2 0 107 13  0 0  48 16  H 52 V 19 H 164
WIRE2 0 145 10  0 0  46 13  H 35 V 19 V 19 V 19 H 194
WIRE2 255 31 13  0 0  40 16  H -89 V -19
WIRE2 0 164 7  0 0  46 10  H 96 V -19
WIRE2 0 88 10  0 0  48 14  H 86 V -19
WIRE2 0 202 7  0 0  48 11  H 26 V 19
WIRE2 0 129 13  0 0  45 19  H 25 V 19
```
</details>

---

### Sample 230: manhattan_eval_00193

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00193.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00193_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5910 |
| DICE | 0.7429 |
| BOUNDARY_F1 | 0.6574 |
| SKELETON_F1 | 0.5130 |
| ASSD | 3.0558 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 0  45 10  H -124
WIRE2 255 222 8  0 0  45 13  H -113 V 12
WIRE2 0 192 12  0 0  48 17  H 226 V 12 V 12 V 12
WIRE2 0 168 12  0 0  44 15  H 155
WIRE2 0 180 8  0 0  0 0  H 255
WIRE2 0 144 12  0 0  43 18  H 162
WIRE2 255 60 13  0 0  46 18  H -89
WIRE2 0 108 12  0 0  46 16  H 60 V 12 V 12 V 12 V 12
WIRE2 0 120 9  0 0  48 12  H 181 V -12
WIRE2 255 24 13  0 0  0 0  H -255
WIRE2 0 84 9  0 0  44 14  H 143 V 12
WIRE2 255 204 7  0 0  47 11  H -182
WIRE2 255 48 8  0 0  49 14  H -85 V 12
WIRE2 255 36 7  0 0  48 13  H -148 V 12
WIRE2 255 156 12  0 0  46 17  H -71
WIRE2 255 96 13  0 0  47 16  H -50
WIRE2 255 132 7  0 0  42 13  H -19
WIRE2 0 72 11  0 0  49 15  H 61 V -12
WIRE2 0 117 11  0 0  46 17  H 47
WIRE2 255 216 7  0 0  44 10  H -78
WIRE2 0 12 11  0 0  44 14  H 57
```
</details>

---

### Sample 231: manhattan_eval_00194

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00194.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00194_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5988 |
| DICE | 0.7491 |
| BOUNDARY_F1 | 0.7211 |
| SKELETON_F1 | 0.7105 |
| ASSD | 2.9213 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 156 7  0 0  46 11  H -172 V 16
WIRE2 255 204 7  0 0  43 12  H -25 V -16
WIRE2 255 108 9  0 0  45 13  H -229 V 16
WIRE2 0 236 10  0 0  46 15  H 152 V -16
WIRE2 0 188 8  0 0  45 10  H 209 V 16
WIRE2 255 44 11  0 0  46 15  H -32 V -16
WIRE2 255 12 8  0 0  43 12  H -174
WIRE2 255 76 9  0 0  47 13  H -119 V -16
WIRE2 255 60 12  0 0  43 15  H -142 V -16
WIRE2 255 124 13  0 0  47 16  H -61
WIRE2 255 28 7  0 0  46 13  H -25 V 16
WIRE2 255 92 11  0 0  48 15  H -122 V -16
WIRE2 255 220 12  0 0  45 15  H -74
WIRE2 255 172 13  0 0  47 16  H -34
WIRE2 0 140 9  0 0  49 13  H 155 V -16
```
</details>

---

### Sample 232: manhattan_eval_00195

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00195.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00195_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5196 |
| DICE | 0.6838 |
| BOUNDARY_F1 | 0.6665 |
| SKELETON_F1 | 0.6083 |
| ASSD | 3.0125 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 221 8  0 0  47 13  H 164
WIRE2 0 12 12  0 0  45 16  H 116 V 21 H 139
WIRE2 0 54 7  0 0  45 11  H 35 V -21
WIRE2 0 180 7  0 0  43 10  H 209 V -21 V -21 V -21 V -21 V -21
WIRE2 0 159 10  0 0  49 14  H 180
WIRE2 255 207 10  0 0  46 15  H -48
WIRE2 255 75 10  0 0  44 16  H -52 V 21
WIRE2 255 243 8  0 0  46 12  H -76 V -21 H -168
WIRE2 255 117 7  0 0  44 11  H -25 V 21
WIRE2 255 138 12  0 0  47 18  H -17 V -21
WIRE2 255 33 10  0 0  49 13  H -125 V 21
WIRE2 255 96 11  0 0  49 13  H -15
WIRE2 0 192 10  0 0  0 0  H 255
```
</details>

---

### Sample 233: manhattan_eval_00196

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00196.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00196_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4317 |
| DICE | 0.6031 |
| BOUNDARY_F1 | 0.4197 |
| SKELETON_F1 | 0.3086 |
| ASSD | 4.0006 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 64 10  0 0  45 14  H -44 V 17 V 17 H -156
WIRE2 255 148 9  0 0  49 12  H -114 V 17 V 17 H -130
WIRE2 255 114 12  0 0  44 18  H -230
WIRE2 255 216 7  0 0  47 10  H -78 V 17 H -20
WIRE2 255 182 12  0 0  47 15  H -35 V 17 H -12
WIRE2 255 131 13  0 0  47 15  H -157 V -17 H -11
WIRE2 0 165 10  0 0  47 15  H 91
WIRE2 0 199 13  0 0  45 16  H 80 V 17
WIRE2 255 12 10  0 0  47 13  H -214 V 17
WIRE2 0 46 9  0 0  46 12  H 198 V -17 H 42
WIRE2 255 97 7  0 0  46 11  H -103 V 17
WIRE2 255 80 12  0 0  43 15  H -173 V 17 V 17 H -79
WIRE2 0 233 11  0 0  43 14  H 109
WIRE2 255 29 7  0 0  45 12  H -17
WIRE2 255 207 7  0 0  45 11  H -76
WIRE2 0 126 13  0 0  43 16  H 14
WIRE2 0 73 10  0 0  44 13  H 41
```
</details>

---

### Sample 234: manhattan_eval_00197

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00197.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00197_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4864 |
| DICE | 0.6545 |
| BOUNDARY_F1 | 0.6701 |
| SKELETON_F1 | 0.4852 |
| ASSD | 2.6656 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 228 9  0 0  47 11  H 90 V -12
WIRE2 255 120 11  0 0  0 0  H -255
WIRE2 255 168 9  0 0  49 11  H -123 V -12 H -60
WIRE2 255 216 12  0 0  48 14  H -201
WIRE2 0 204 12  0 0  49 17  H 97
WIRE2 0 156 7  0 0  48 11  H 191
WIRE2 255 192 9  0 0  48 15  H -39 V -12
WIRE2 0 12 10  0 0  48 15  H 51 V 12
WIRE2 0 132 9  0 0  47 15  H 161
WIRE2 0 144 8  0 0  43 12  H 46
WIRE2 255 36 11  0 0  49 14  H -110 V 12
WIRE2 0 96 8  0 0  48 14  H 43 V -12 V -12 H 212
WIRE2 255 84 8  0 0  47 11  H -184 V 12 H -65
WIRE2 255 108 13  0 0  43 16  H -161 V 12 H -63
WIRE2 255 60 7  0 0  49 13  H -165 V -12
WIRE2 255 180 9  0 0  48 15  H -30 V -12
WIRE2 255 48 9  0 0  47 12  H -195 V 12
WIRE2 255 138 7  0 0  48 10  H -113
WIRE2 0 24 8  0 0  47 12  H 25 V 12 V 12 V 12 V 12
WIRE2 0 164 13  0 0  48 16  H 75 V 12
```
</details>

---

### Sample 235: manhattan_eval_00198

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00198.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00198_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6112 |
| DICE | 0.7587 |
| BOUNDARY_F1 | 0.7086 |
| SKELETON_F1 | 0.6099 |
| ASSD | 2.5867 |
| HD95 | 13.6015 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 144 10  0 0  0 0  H 117 V -12 H 138
WIRE2 255 168 11  0 0  43 15  H -80
WIRE2 0 180 9  0 0  48 14  H 48 V 12
WIRE2 0 204 9  0 0  46 11  H 60 V 12
WIRE2 255 228 12  0 0  43 15  H -145 V 12
WIRE2 255 96 11  0 0  45 16  H -165
WIRE2 0 12 7  0 0  46 10  H 213 V 12
WIRE2 0 132 7  0 0  46 12  H 12 V 12
WIRE2 255 216 7  0 0  0 0  H -255
WIRE2 0 108 8  0 0  46 11  H 137 V -12 H 113
WIRE2 255 60 9  0 0  45 15  H -32 V 12 V 12 V 12 V 12
WIRE2 0 240 12  0 0  47 16  H 32 V -12
WIRE2 0 192 12  0 0  45 17  H 106
WIRE2 0 48 12  0 0  0 0  H 255
WIRE2 0 72 10  0 0  48 13  H 80 V 12
WIRE2 255 84 8  0 0  44 11  H -41
WIRE2 255 36 7  0 0  49 10  H -55 V -12
WIRE2 0 24 9  0 0  48 13  H 124
WIRE2 255 156 7  0 0  49 11  H -52 V -12
WIRE2 255 120 13  0 0  48 17  H -235 V 12 V 12 V 12 V 12
```
</details>

---

### Sample 236: manhattan_eval_00199

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00199.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00199_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4449 |
| DICE | 0.6159 |
| BOUNDARY_F1 | 0.4345 |
| SKELETON_F1 | 0.2984 |
| ASSD | 3.6677 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 117 9  0 0  0 0  H 69 V 15 H 186
WIRE2 255 207 13  0 0  0 0  H -255
WIRE2 255 222 12  0 0  0 0  H -255
WIRE2 0 132 9  0 0  49 13  H 56
WIRE2 0 102 12  0 0  45 16  H 66 V 15
WIRE2 0 147 12  0 0  47 17  H 56 V -15
WIRE2 0 87 10  0 0  45 15  H 49
WIRE2 0 12 7  0 0  45 10  H 117 V 15
WIRE2 0 27 11  0 0  48 15  H 62
WIRE2 0 177 12  0 0  0 0  H 255
WIRE2 0 57 8  0 0  45 12  H 155 V -15 V -15 V -15 H 60
WIRE2 0 237 8  0 0  44 11  H 45 V -15
WIRE2 255 162 10  0 0  45 14  H -111 V 15
WIRE2 0 72 11  0 0  48 15  H 179 V 15
```
</details>

---

### Sample 237: manhattan_eval_00200

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00200.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00200_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6426 |
| DICE | 0.7825 |
| BOUNDARY_F1 | 0.6506 |
| SKELETON_F1 | 0.6408 |
| ASSD | 2.3204 |
| HD95 | 15.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 50 10  0 0  0 0  H 255
WIRE2 0 33 8  0 0  0 0  H 233 V -21 H 22
WIRE2 255 207 10  0 0  47 12  H -94 V -21
WIRE2 255 117 11  0 0  43 16  H -101 V 21 V 21 H -73
WIRE2 0 222 10  0 0  0 0  H 255
WIRE2 255 159 10  0 0  47 15  H -136
WIRE2 255 96 10  0 0  43 15  H -77 V -21 H -177
WIRE2 255 12 10  0 0  43 15  H -18 V 21
WIRE2 0 243 12  0 0  46 16  H 182
WIRE2 0 138 9  0 0  49 14  H 42
WIRE2 0 180 10  0 0  45 13  H 70
```
</details>

---

### Sample 238: manhattan_eval_00201

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00201.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00201_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6579 |
| DICE | 0.7937 |
| BOUNDARY_F1 | 0.7855 |
| SKELETON_F1 | 0.7649 |
| ASSD | 2.2932 |
| HD95 | 19.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 8  0 0  45 12  H 40
WIRE2 255 243 9  0 0  48 14  H -192
WIRE2 255 222 7  0 0  45 10  H -45 V -21
WIRE2 255 201 13  0 0  44 17  H -25 V 21
WIRE2 0 138 8  0 0  49 14  H 45 V -21
WIRE2 0 243 9  0 0  44 14  H 49
WIRE2 255 159 7  0 0  48 13  H -115 V 21
WIRE2 255 75 10  0 0  0 0  H -223 V -21 H -32
WIRE2 255 12 10  0 0  45 16  H -202 V 21 H -14
WIRE2 255 33 10  0 0  44 12  H -159
WIRE2 255 96 7  0 0  43 11  H -219 V -21
WIRE2 255 54 12  0 0  44 17  H -208 V 21
WIRE2 0 222 8  0 0  49 12  H 28 V 21 H 23
WIRE2 0 180 9  0 0  44 12  H 67
```
</details>

---

### Sample 239: manhattan_eval_00202

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00202.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00202_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7056 |
| DICE | 0.8274 |
| BOUNDARY_F1 | 0.6829 |
| SKELETON_F1 | 0.5221 |
| ASSD | 2.9170 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 108 9  0 0  0 0  H 255
WIRE2 0 168 13  0 0  46 17  H 95 V -12
WIRE2 0 192 13  0 0  44 17  H 145 V -12
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 0 48 12  0 0  47 15  H 90 V 12
WIRE2 255 216 12  0 0  45 17  H -124
WIRE2 0 24 13  0 0  0 0  H 255
WIRE2 0 228 7  0 0  49 11  H 65
WIRE2 255 156 13  0 0  48 17  H -231 V -12 V -12 H -16
WIRE2 255 144 9  0 0  43 13  H -187
WIRE2 255 120 8  0 0  0 0  H -255
WIRE2 0 204 10  0 0  43 14  H 173 V -12 V -12 H 69
WIRE2 0 60 9  0 0  45 13  H 58 V 12
WIRE2 0 84 11  0 0  46 16  H 99
WIRE2 0 96 10  0 0  44 13  H 141 V -12
WIRE2 0 180 13  0 0  45 16  H 72 V -12
WIRE2 255 36 7  0 0  0 0  H -255
WIRE2 0 72 10  0 0  49 15  H 50
WIRE2 0 132 12  0 0  44 18  H 233
```
</details>

---

### Sample 240: manhattan_eval_00203

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00203.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00203_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5229 |
| DICE | 0.6867 |
| BOUNDARY_F1 | 0.5102 |
| SKELETON_F1 | 0.3320 |
| ASSD | 3.1924 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 132 7  0 0  47 11  H -27 V -15
WIRE2 255 117 11  0 0  0 0  H -255
WIRE2 255 27 12  0 0  44 14  H -117 V -15
WIRE2 255 192 10  0 0  40 16  H -174 V 15
WIRE2 0 162 7  0 0  44 12  H 102 V 15 V 15 V 15
WIRE2 255 12 9  0 0  0 0  H -255
WIRE2 255 222 13  0 0  48 17  H -156 V -15
WIRE2 255 72 7  0 0  47 10  H -40 V 15
WIRE2 0 147 8  0 0  45 11  H 118 V 15 V 15 V 15 V 15
WIRE2 255 42 13  0 0  49 16  H -119 V 15
WIRE2 0 207 8  0 0  49 13  H 35 V -15 V -15 H 126
WIRE2 255 87 11  0 0  45 16  H -26 V 15 V 15 H -157
WIRE2 0 177 9  0 0  46 13  H 162
WIRE2 0 237 8  0 0  48 12  H 72 V -15
WIRE2 0 21 13  0 0  42 17  H 138
WIRE2 0 102 11  0 0  43 14  H 115 V 15 H 84
WIRE2 0 57 13  0 0  47 16  H 123 V -15 H 102
WIRE2 0 182 8  0 0  45 11  H 25 V -15
WIRE2 0 222 9  0 0  47 13  H 68 V -15 V -15 H 12
WIRE2 0 126 11  0 0  47 13  H 16 V -15
WIRE2 0 82 8  0 0  48 10  H 192 V 15 V 15 V 15 V 15
```
</details>

---

### Sample 241: manhattan_eval_00204

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00204.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00204_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4342 |
| DICE | 0.6055 |
| BOUNDARY_F1 | 0.5218 |
| SKELETON_F1 | 0.3525 |
| ASSD | 3.2100 |
| HD95 | 13.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 188 7  0 0  45 11  H -124 V 16 V 16 H -22
WIRE2 0 108 9  0 0  0 0  H 33 V -16 H 222
WIRE2 255 12 13  0 0  48 16  H -71 V 16 V 16 V 16 H -125
WIRE2 255 156 8  0 0  45 10  H -78 V -16
WIRE2 255 172 10  0 0  45 15  H -59 V -16
WIRE2 255 236 12  0 0  0 0  H -255
WIRE2 0 76 7  0 0  47 11  H 99 V -16
WIRE2 255 124 13  0 0  47 17  H -69
WIRE2 255 52 10  0 0  45 16  H -60
WIRE2 0 220 12  0 0  47 15  H 63
WIRE2 0 28 12  0 0  45 16  H 152 V 16 H 15
WIRE2 0 92 8  0 0  48 11  H 54
WIRE2 0 44 11  0 0  48 14  H 34 V -16
WIRE2 0 204 12  0 0  43 16  H 77 V 16
WIRE2 255 140 7  0 0  49 11  H -43
WIRE2 255 60 10  0 0  49 15  H -28
WIRE2 0 196 9  0 0  46 11  H 61 V -16 V -16 V -16 H 155
```
</details>

---

### Sample 242: manhattan_eval_00205

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00205.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00205_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6868 |
| DICE | 0.8143 |
| BOUNDARY_F1 | 0.8285 |
| SKELETON_F1 | 0.8174 |
| ASSD | 1.5323 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 236 9  0 0  0 0  H 255
WIRE2 255 138 7  0 0  45 10  H -34 V 14 V 14 V 14 V 14
WIRE2 0 12 12  0 0  0 0  H 255
WIRE2 0 124 7  0 0  48 10  H 141
WIRE2 0 222 11  0 0  45 15  H 85 V -14
WIRE2 0 68 12  0 0  48 18  H 159 V 14
WIRE2 0 110 10  0 0  46 12  H 158 V -14 V -14 V -14 H 74
WIRE2 255 180 7  0 0  44 10  H -179 V -14 V -14 H -37
WIRE2 255 166 9  0 0  0 0  H -255
WIRE2 255 96 10  0 0  46 14  H -65 V -14
WIRE2 255 26 10  0 0  0 0  H -255
WIRE2 0 54 8  0 0  47 14  H 43 V 14
WIRE2 0 40 11  0 0  48 14  H 134 V -14
WIRE2 255 208 8  0 0  43 11  H -94
WIRE2 255 82 11  0 0  43 16  H -42 V 14
WIRE2 0 194 7  0 0  49 13  H 159
```
</details>

---

### Sample 243: manhattan_eval_00206

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00206.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00206_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7363 |
| DICE | 0.8481 |
| BOUNDARY_F1 | 0.6855 |
| SKELETON_F1 | 0.5437 |
| ASSD | 3.1378 |
| HD95 | 20.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 180 10  0 0  46 12  H 101 V 12 V 12 H 139
WIRE2 255 228 8  0 0  49 13  H -181 V -12 V -12 H -11
WIRE2 255 144 13  0 0  49 15  H -132
WIRE2 255 24 10  0 0  44 14  H -148 V 12
WIRE2 255 216 7  0 0  0 0  H -255
WIRE2 0 168 7  0 0  45 12  H 86
WIRE2 255 192 10  0 0  45 15  H -115 V 12
WIRE2 255 156 13  0 0  47 16  H -204
WIRE2 255 120 11  0 0  47 17  H -39
WIRE2 0 96 9  0 0  0 0  H 255
WIRE2 0 72 12  0 0  43 17  H 138 V -12
WIRE2 255 108 8  0 0  47 12  H -48 V 12
WIRE2 255 132 9  0 0  44 11  H -124
WIRE2 255 204 13  0 0  45 16  H -155
WIRE2 255 240 8  0 0  47 12  H -217
WIRE2 0 36 7  0 0  48 11  H 120
WIRE2 0 12 10  0 0  43 15  H 52 V 12
WIRE2 255 84 11  0 0  47 17  H -227
WIRE2 255 48 11  0 0  0 0  H -255
WIRE2 255 60 10  0 0  0 0  H -255
```
</details>

---

### Sample 244: manhattan_eval_00207

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00207.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00207_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6536 |
| DICE | 0.7905 |
| BOUNDARY_F1 | 0.7797 |
| SKELETON_F1 | 0.8023 |
| ASSD | 2.1501 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 114 8  0 0  0 0  H -125 V 21 H -130
WIRE2 0 222 7  0 0  48 11  H 196
WIRE2 255 201 7  0 0  45 12  H -193
WIRE2 255 12 10  0 0  49 14  H -117
WIRE2 255 33 7  0 0  49 11  H -62
WIRE2 255 138 7  0 0  43 10  H -84
WIRE2 0 54 8  0 0  45 13  H 188 V -21
WIRE2 0 96 10  0 0  0 0  H 255
WIRE2 255 243 12  0 0  44 15  H -154
WIRE2 0 180 7  0 0  0 0  H 255
WIRE2 0 75 11  0 0  0 0  H 255
WIRE2 0 159 7  0 0  45 11  H 55
```
</details>

---

### Sample 245: manhattan_eval_00208

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00208.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00208_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4004 |
| DICE | 0.5719 |
| BOUNDARY_F1 | 0.4303 |
| SKELETON_F1 | 0.3358 |
| ASSD | 4.2043 |
| HD95 | 22.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 204 11  0 0  47 16  H -188 V 16
WIRE2 255 236 10  0 0  47 13  H -37 V -16 V -16 V -16 V -16 H -10
WIRE2 255 92 8  0 0  45 10  H -129 V 16
WIRE2 255 44 10  0 0  45 12  H -196 V 16
WIRE2 255 124 11  0 0  46 17  H -125 V 16
WIRE2 255 156 13  0 0  48 18  H -58
WIRE2 0 188 12  0 0  47 17  H 28 V -16
WIRE2 255 172 9  0 0  49 15  H -59 V 16 V 16 V 16 H -79
WIRE2 0 220 10  0 0  45 15  H 37 V -16
WIRE2 0 12 8  0 0  47 11  H 136
WIRE2 255 108 11  0 0  43 16  H -46 V -16 H -60
WIRE2 0 76 12  0 0  48 17  H 53 V -16
WIRE2 255 28 12  0 0  47 17  H -93
WIRE2 255 60 7  0 0  46 11  H -68
WIRE2 0 196 12  0 0  45 17  H 25 V -16
```
</details>

---

### Sample 246: manhattan_eval_00209

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00209.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00209_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6092 |
| DICE | 0.7572 |
| BOUNDARY_F1 | 0.6918 |
| SKELETON_F1 | 0.7079 |
| ASSD | 2.7350 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 147 8  0 0  48 11  H 133 V 15
WIRE2 0 27 7  0 0  47 10  H 36 V 15
WIRE2 255 162 12  0 0  49 15  H -121
WIRE2 255 87 8  0 0  43 14  H -95 V 15
WIRE2 0 57 10  0 0  44 15  H 78 V -15
WIRE2 0 192 13  0 0  46 18  H 186 V 15
WIRE2 0 222 10  0 0  46 13  H 56
WIRE2 255 102 9  0 0  43 15  H -153 V 15 H -11
WIRE2 255 72 10  0 0  46 14  H -26 V 15
WIRE2 0 207 10  0 0  45 14  H 104 V -15
WIRE2 0 42 10  0 0  45 13  H 162 V -15
WIRE2 0 12 13  0 0  0 0  H 255
WIRE2 0 117 10  0 0  48 15  H 37 V 15 V 15 V 15 V 15 H 22
WIRE2 0 237 7  0 0  44 12  H 81 V -15 H 11
WIRE2 255 132 7  0 0  45 11  H -25 V -15 V -15 V -15 H -57
```
</details>

---

### Sample 247: manhattan_eval_00210

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00210.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00210_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6632 |
| DICE | 0.7975 |
| BOUNDARY_F1 | 0.7598 |
| SKELETON_F1 | 0.7658 |
| ASSD | 2.4172 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 10  45 11  H -161 V 21
WIRE2 255 222 7  0 10  48 12  H -132 V -21 V -21 V -21 H -57
WIRE2 0 117 12  0 12  45 17  H 80 V 21 V 21 H 12
WIRE2 0 75 9  0 11  45 12  H 148
WIRE2 0 243 11  0 12  45 16  H 49 V -21
WIRE2 255 159 7  0 10  48 13  H -124
WIRE2 0 138 8  0 12  48 13  H 25 V 21
WIRE2 0 96 11  0 13  49 16  H 40 V 21
WIRE2 255 54 7  0 12  44 10  H -183
WIRE2 0 33 12  0 13  43 18  H 63 V -21
WIRE2 0 180 9  0 12  0 10  H 255
WIRE2 255 201 13  0 13  0 16  H -255
```
</details>

---

### Sample 248: manhattan_eval_00211

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00211.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00211_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5392 |
| DICE | 0.7006 |
| BOUNDARY_F1 | 0.4968 |
| SKELETON_F1 | 0.3251 |
| ASSD | 3.2628 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 207 9  0 0  44 11  H -234
WIRE2 255 12 10  0 0  43 16  H -128
WIRE2 255 129 12  0 0  0 0  H -255
WIRE2 0 102 12  0 0  44 17  H 153
WIRE2 255 192 9  0 0  48 11  H -228
WIRE2 255 180 7  0 0  46 11  H -190
WIRE2 255 159 11  0 0  0 0  H -255
WIRE2 255 222 8  0 0  0 0  H -255
WIRE2 255 168 10  0 0  46 16  H -217 V 13
WIRE2 255 216 9  0 0  46 15  H -25
WIRE2 255 77 7  0 0  0 0  H -255
WIRE2 255 64 10  0 0  43 14  H -143
WIRE2 255 51 8  0 0  49 14  H -177
WIRE2 0 116 13  0 0  48 18  H 155
WIRE2 255 90 10  0 0  49 13  H -42
WIRE2 0 38 11  0 0  40 15  H 164
WIRE2 255 145 11  0 0  0 0  H -255
WIRE2 0 131 11  0 0  43 16  H 138 V -13
WIRE2 255 173 10  0 0  46 15  H -206 V 13 V 13 V 13 V 13
WIRE2 255 83 8  0 0  47 14  H -25 V 13
WIRE2 255 25 9  0 0  42 14  H -128
WIRE2 0 12 11  0 0  45 14  H 25 V -13
```
</details>

---

### Sample 249: manhattan_eval_00212

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00212.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00212_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6417 |
| DICE | 0.7817 |
| BOUNDARY_F1 | 0.7360 |
| SKELETON_F1 | 0.7324 |
| ASSD | 2.2950 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 76 7  0 0  0 0  H 134 V 16 H 121
WIRE2 0 204 10  0 0  0 0  H 255
WIRE2 255 140 12  0 0  48 17  H -54 V 16 V 16 H -106
WIRE2 255 124 11  0 0  48 16  H -123 V -16
WIRE2 255 108 11  0 0  47 15  H -172
WIRE2 255 156 12  0 0  0 0  H -255
WIRE2 255 220 11  0 0  47 16  H -55 V 16 H -178
WIRE2 0 44 8  0 0  46 13  H 98
WIRE2 0 60 8  0 0  0 0  H 185 V -16 H 70
WIRE2 0 236 11  0 0  44 16  H 79 V 16
WIRE2 0 172 13  0 0  45 15  H 102 V 16 V 16 H 100
WIRE2 255 188 9  0 0  44 11  H -59
WIRE2 255 28 13  0 0  48 18  H -63 V 16
WIRE2 255 92 11  0 0  45 15  H -70 V -16
WIRE2 0 216 8  0 0  49 13  H 79 V 16
WIRE2 255 12 10  0 0  44 15  H -101
```
</details>

---

### Sample 250: manhattan_eval_00213

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00213.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00213_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.7191 |
| DICE | 0.8366 |
| BOUNDARY_F1 | 0.8245 |
| SKELETON_F1 | 0.8188 |
| ASSD | 1.5878 |
| HD95 | 9.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 76 8  0 0  49 12  H 236 V 16
WIRE2 255 12 10  0 0  0 0  H -255
WIRE2 255 28 11  0 0  49 14  H -181 V 16
WIRE2 0 108 7  0 0  46 12  H 228 V -16 V -16 V -16 H 17
WIRE2 0 220 7  0 0  0 0  H 255
WIRE2 0 44 11  0 0  47 16  H 178 V 16
WIRE2 255 172 13  0 0  46 15  H -212 V 16 H -21
WIRE2 0 204 13  0 0  43 16  H 83 V 16
WIRE2 255 92 11  0 0  48 16  H -38
WIRE2 255 140 10  0 0  48 15  H -140 V 16
WIRE2 0 188 12  0 0  43 16  H 83 V -16 V -16 H 110
WIRE2 0 60 7  0 0  49 11  H 202 V 16
WIRE2 255 156 10  0 0  49 13  H -178 V -16
WIRE2 255 124 8  0 0  0 0  H -255
WIRE2 0 236 8  0 0  49 14  H 31 V -16 V -16 H 16
```
</details>

---

### Sample 251: manhattan_eval_00214

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00214.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00214_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6892 |
| DICE | 0.8160 |
| BOUNDARY_F1 | 0.7791 |
| SKELETON_F1 | 0.8014 |
| ASSD | 2.1691 |
| HD95 | 15.8114 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 243 11  0 0  49 14  H 135 V -21
WIRE2 0 12 10  0 0  47 15  H 100 V 21 H 117
WIRE2 0 138 7  0 0  44 11  H 201 V -21 V -21 V -21 V -21 H 54
WIRE2 255 180 9  0 0  45 13  H -241
WIRE2 0 96 11  0 0  47 17  H 52 V -21 H 54
WIRE2 0 201 9  0 0  47 11  H 130 V -21
WIRE2 255 222 12  0 0  46 17  H -64 V -21 V -21 H -112
WIRE2 0 117 7  0 0  45 10  H 108
WIRE2 255 75 9  0 0  44 15  H -122 V -21 V -21 H -104
WIRE2 255 54 10  0 0  44 16  H -81 V 21 V 21 V 21 H -24
WIRE2 0 159 13  0 0  43 18  H 188
```
</details>

---

### Sample 252: manhattan_eval_00215

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00215.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00215_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3529 |
| DICE | 0.5217 |
| BOUNDARY_F1 | 0.4411 |
| SKELETON_F1 | 0.2803 |
| ASSD | 4.0421 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 220 8  0 0  43 12  H -146
WIRE2 255 88 8  0 0  48 11  H -123
WIRE2 255 204 13  0 0  46 17  H -206 V -16 H -33
WIRE2 0 236 12  0 0  45 18  H 184 V -16
WIRE2 0 140 13  0 0  46 15  H 72 V -16
WIRE2 255 12 11  0 0  49 14  H -230 V 16 V 16 V 16 V 16
WIRE2 0 188 7  0 0  45 13  H 31 V 16
WIRE2 0 156 11  0 0  46 14  H 34 V 16
WIRE2 255 92 8  0 0  47 14  H -53
WIRE2 0 124 7  0 0  44 13  H 106 V 16 H 116
WIRE2 255 60 9  0 0  44 14  H -51 V -16
WIRE2 0 172 7  0 0  48 13  H 27 V 16
WIRE2 255 44 9  0 0  45 13  H -25 V 16
WIRE2 0 28 8  0 0  46 14  H 49
WIRE2 255 108 13  0 0  44 16  H -95 V -16 H -111
```
</details>

---

### Sample 253: manhattan_eval_00216

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00216.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00216_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4893 |
| DICE | 0.6571 |
| BOUNDARY_F1 | 0.5265 |
| SKELETON_F1 | 0.4500 |
| ASSD | 3.2986 |
| HD95 | 11.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 124 7  0 0  45 10  H 184 V -13
WIRE2 0 181 10  0 0  49 14  H 233
WIRE2 0 90 13  0 0  47 16  H 223
WIRE2 0 25 10  0 0  0 0  H 255
WIRE2 255 233 7  0 0  45 12  H -35 V -13 V -13 H -60
WIRE2 255 168 7  0 0  45 11  H -208 V -13
WIRE2 255 155 10  0 0  45 16  H -27 V 13
WIRE2 0 51 10  0 0  48 14  H 129 V -13
WIRE2 0 116 7  0 0  44 10  H 49
WIRE2 255 142 12  0 0  49 16  H -28 V 13
WIRE2 0 77 12  0 0  48 17  H 199 V 13
WIRE2 0 194 9  0 0  0 0  H 255
WIRE2 255 12 11  0 0  48 15  H -66 V 13 V 13 H -188
WIRE2 255 207 13  0 0  43 16  H -136 V 13
WIRE2 255 64 12  0 0  46 17  H -19
WIRE2 0 38 10  0 0  43 13  H 25 V 13
WIRE2 0 103 12  0 0  44 17  H 46
WIRE2 255 220 12  0 0  44 15  H -44
WIRE2 0 236 9  0 0  45 11  H 125 V -13 H 32
WIRE2 0 138 7  0 0  46 10  H 199 V -13 V -13 H 12
WIRE2 255 80 9  0 0  44 11  H -28 V 13
```
</details>

---

### Sample 254: manhattan_eval_00217

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00217.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00217_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3578 |
| DICE | 0.5270 |
| BOUNDARY_F1 | 0.3924 |
| SKELETON_F1 | 0.2537 |
| ASSD | 4.0423 |
| HD95 | 17.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 7  0 0  44 10  H 228 V -21 V -21 H 21
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 255 96 13  0 0  48 17  H -38 V 21 V 21 V 21 V 21
WIRE2 0 54 8  0 0  43 11  H 103 V 21
WIRE2 0 138 9  0 0  45 13  H 175 V 21 H 27
WIRE2 255 201 7  0 0  48 13  H -61 V 21 V 21
WIRE2 255 222 8  0 0  43 13  H -29 V -21 V -21 V -21 H -44
WIRE2 255 75 7  0 0  43 11  H -113 V 21
WIRE2 255 33 12  0 0  46 17  H -76 V -21
WIRE2 255 159 12  0 0  43 17  H -41 V -21
WIRE2 0 243 8  0 0  48 11  H 168
WIRE2 0 246 8  0 0  49 13  H 38
WIRE2 0 225 13  0 0  43 16  H 52 V -21 H 56
WIRE2 0 180 8  0 0  45 10  H 42
```
</details>

---

### Sample 255: manhattan_eval_00218

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00218.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00218_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5031 |
| DICE | 0.6694 |
| BOUNDARY_F1 | 0.6302 |
| SKELETON_F1 | 0.4421 |
| ASSD | 2.5319 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 26 8  0 0  0 0  H 255
WIRE2 0 110 12  0 0  0 0  H 255
WIRE2 255 12 10  0 0  49 13  H -62 V 14
WIRE2 0 180 11  0 0  0 0  H 255
WIRE2 0 124 7  0 0  47 10  H 121 V -14 H 64
WIRE2 255 152 9  0 0  48 12  H -195 V 14
WIRE2 0 194 8  0 0  0 0  H 255
WIRE2 0 96 10  0 0  48 15  H 36 V -14
WIRE2 255 138 10  0 0  43 15  H -67 V -14
WIRE2 255 208 8  0 0  0 0  H -255
WIRE2 255 166 12  0 0  45 17  H -71 V -14
WIRE2 0 68 7  0 0  0 0  H 255
WIRE2 0 54 11  0 0  43 16  H 32 V -14
WIRE2 0 222 12  0 0  46 14  H 40
WIRE2 0 236 9  0 0  47 13  H 167 V -14 H 41
WIRE2 0 40 8  0 0  43 12  H 25 V 14
WIRE2 255 102 12  0 0  47 17  H -168
WIRE2 255 126 7  0 0  46 10  H -56 V -14 V -14 H -87
WIRE2 255 82 7  0 0  47 10  H -118
WIRE2 0 28 7  0 0  49 12  H 17 V 14
```
</details>

---

### Sample 256: manhattan_eval_00219

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00219.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00219_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6627 |
| DICE | 0.7971 |
| BOUNDARY_F1 | 0.7774 |
| SKELETON_F1 | 0.7418 |
| ASSD | 1.8457 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 147 8  0 0  0 0  H -255
WIRE2 255 12 10  0 0  43 12  H -139 V 15
WIRE2 255 192 7  0 0  45 11  H -44 V -15 H -13
WIRE2 0 117 10  0 0  43 12  H 47 V -15 V -15 V -15 H 168
WIRE2 255 162 7  0 0  43 11  H -184 V -15 H -12
WIRE2 255 27 10  0 0  44 15  H -230 V 15
WIRE2 255 102 10  0 0  0 0  H -255
WIRE2 255 72 9  0 0  43 13  H -196 V -15
WIRE2 255 207 11  0 0  47 16  H -93
WIRE2 255 132 12  0 0  44 15  H -138 V 15 H -117
WIRE2 255 42 8  0 0  44 12  H -101 V -15
WIRE2 255 222 12  0 0  49 15  H -164 V -15
WIRE2 0 87 11  0 0  45 14  H 18 V -15
WIRE2 0 57 11  0 0  46 17  H 19 V 15
WIRE2 255 237 13  0 0  43 15  H -186 V -15 V -15 V -15 V -15 H -65
```
</details>

---

### Sample 257: manhattan_eval_00220

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00220.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00220_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5060 |
| DICE | 0.6720 |
| BOUNDARY_F1 | 0.5748 |
| SKELETON_F1 | 0.3808 |
| ASSD | 3.0692 |
| HD95 | 10.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 168 9  0 0  0 0  H -255
WIRE2 255 12 8  0 0  47 11  H -177 V 14
WIRE2 255 222 8  0 0  0 0  H -255
WIRE2 255 180 8  0 0  48 10  H -155
WIRE2 255 208 9  0 0  48 14  H -132 V -14
WIRE2 255 96 10  0 0  0 0  H -255
WIRE2 0 138 9  0 0  46 14  H 44
WIRE2 0 110 11  0 0  47 15  H 60 V -14
WIRE2 255 26 9  0 0  48 13  H -114 V 14 V 14 V 14 V 14
WIRE2 0 40 13  0 0  43 18  H 40 V -14
WIRE2 255 82 11  0 0  0 0  H -255
WIRE2 255 152 13  0 0  46 16  H -47 V -14
WIRE2 255 124 10  0 0  44 15  H -105 V -14
WIRE2 255 236 12  0 0  47 14  H -121 V -14
WIRE2 0 230 11  0 0  43 14  H 118 V -14
WIRE2 255 54 9  0 0  48 12  H -26 V 14
WIRE2 255 194 7  0 0  43 13  H -243
WIRE2 255 68 7  0 0  42 10  H -25 V -14 V -14 H -46
WIRE2 255 126 13  0 0  43 16  H -195 V 14
WIRE2 255 102 11  0 0  44 16  H -217
WIRE2 255 176 11  0 0  49 15  H -112
WIRE2 255 38 7  0 0  49 10  H -49
```
</details>

---

### Sample 258: manhattan_eval_00221

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00221.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00221_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4016 |
| DICE | 0.5730 |
| BOUNDARY_F1 | 0.5203 |
| SKELETON_F1 | 0.2693 |
| ASSD | 3.9410 |
| HD95 | 25.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 12 12  0 0  47 15  H 67 V 21
WIRE2 255 159 13  0 0  46 18  H -50 V -21
WIRE2 255 201 9  0 0  47 11  H -40 V -21
WIRE2 0 138 9  0 0  49 12  H 156 V 21 V 21 H 44
WIRE2 255 180 13  0 0  47 17  H -25 V -21
WIRE2 255 222 8  0 0  48 11  H -245
WIRE2 0 54 9  0 0  44 13  H 59
WIRE2 255 243 12  0 0  47 16  H -53
WIRE2 0 117 11  0 0  44 14  H 162 V 21 H 10
WIRE2 255 162 10  0 0  48 14  H -15
WIRE2 255 33 10  0 0  46 16  H -179 V 21 H -51
WIRE2 255 129 10  0 0  46 13  H -33 V -21
WIRE2 0 75 9  0 0  46 12  H 43 V 21
WIRE2 0 96 11  0 0  47 14  H 182 V 21 H 15
WIRE2 0 39 12  0 0  44 15  H 34 V 21
WIRE2 255 147 9  0 0  48 14  H -35
```
</details>

---

### Sample 259: manhattan_eval_00222

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00222.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00222_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6971 |
| DICE | 0.8216 |
| BOUNDARY_F1 | 0.7101 |
| SKELETON_F1 | 0.5927 |
| ASSD | 2.6234 |
| HD95 | 11.2337 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 168 7  0 0  0 0  H -255
WIRE2 255 12 12  0 0  0 0  H -255
WIRE2 0 180 8  0 0  49 10  H 103 V 12
WIRE2 255 216 13  0 0  45 15  H -40 V -12
WIRE2 255 36 7  0 0  44 11  H -56 V 12
WIRE2 0 108 9  0 0  0 0  H 255
WIRE2 0 156 12  0 0  44 18  H 85
WIRE2 255 120 13  0 0  0 0  H -255
WIRE2 0 24 7  0 0  45 10  H 117 V -12
WIRE2 0 72 12  0 0  45 16  H 188 V -12
WIRE2 0 228 7  0 0  46 10  H 77 V 12
WIRE2 0 204 7  0 0  44 10  H 89
WIRE2 0 192 12  0 0  49 18  H 212 V -12
WIRE2 0 240 10  0 0  47 13  H 36 V -12
WIRE2 255 60 7  0 0  48 11  H -229
WIRE2 255 132 9  0 0  45 12  H -121 V -12
WIRE2 255 96 11  0 0  43 15  H -181 V -12 H -22
WIRE2 255 48 11  0 0  48 16  H -33
WIRE2 255 144 7  0 0  49 10  H -97 V -12
WIRE2 0 138 8  0 0  0 0  H 255
```
</details>

---

### Sample 260: manhattan_eval_00223

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00223.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00223_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6902 |
| DICE | 0.8167 |
| BOUNDARY_F1 | 0.8055 |
| SKELETON_F1 | 0.7459 |
| ASSD | 2.2570 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 243 10  0 0  0 0  H 111 V -21 V -21 V -21 H 144
WIRE2 0 12 8  0 0  49 11  H 80 V 21
WIRE2 0 201 9  0 0  0 0  H 255
WIRE2 0 159 7  0 0  48 10  H 30 V 21
WIRE2 255 180 13  0 0  43 15  H -136 V -21
WIRE2 0 33 9  0 0  47 13  H 59
WIRE2 0 117 12  0 0  46 16  H 182 V 21
WIRE2 255 138 9  0 0  46 13  H -42
WIRE2 0 54 11  0 0  48 15  H 140 V -21
WIRE2 255 75 13  0 0  47 15  H -181 V -21
WIRE2 255 96 8  0 0  0 0  H -255
WIRE2 255 222 9  0 0  45 12  H -63
```
</details>

---

### Sample 261: manhattan_eval_00224

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00224.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00224_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5391 |
| DICE | 0.7005 |
| BOUNDARY_F1 | 0.4278 |
| SKELETON_F1 | 0.2355 |
| ASSD | 3.9458 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 207 7  0 0  43 10  H -42
WIRE2 0 222 13  0 0  43 18  H 131 V -15 V -15 V -15 H 83
WIRE2 0 12 8  0 0  42 14  H 42 V 15
WIRE2 255 147 7  0 0  44 12  H -57
WIRE2 255 132 9  0 0  49 12  H -68
WIRE2 255 117 7  0 0  48 10  H -231
WIRE2 255 192 8  0 0  44 14  H -179
WIRE2 0 177 11  0 0  49 16  H 214 V -15
WIRE2 255 102 10  0 0  45 13  H -37 V 15 V 15 V 15 V 15
WIRE2 255 162 12  0 0  44 17  H -36 V -15
WIRE2 255 72 12  0 0  0 0  H -255
WIRE2 255 12 12  0 0  49 18  H -129 V 15
WIRE2 255 87 13  0 0  40 18  H -185
WIRE2 255 33 13  0 0  44 15  H -123
WIRE2 0 57 12  0 0  47 17  H 100 V 15
WIRE2 0 42 12  0 0  49 18  H 41 V -15
WIRE2 0 237 13  0 0  43 17  H 61 V 15
WIRE2 0 102 9  0 0  46 11  H 98 V -15
WIRE2 255 152 7  0 0  49 11  H -26 V -15 H -21
```
</details>

---

### Sample 262: manhattan_eval_00225

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00225.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00225_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5101 |
| DICE | 0.6756 |
| BOUNDARY_F1 | 0.5024 |
| SKELETON_F1 | 0.2447 |
| ASSD | 3.4560 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 48 13  0 0  0 0  H 168 V 12 H 87
WIRE2 255 228 11  0 0  0 0  H -255
WIRE2 0 180 11  0 0  0 0  H 255
WIRE2 255 216 13  0 0  0 0  H -255
WIRE2 255 192 9  0 0  46 13  H -73 V -12
WIRE2 255 120 9  0 0  47 12  H -113 V -12
WIRE2 255 60 13  0 0  49 18  H -192 V -12
WIRE2 0 12 11  0 0  44 17  H 64 V 12
WIRE2 255 132 9  0 0  46 14  H -31 V 12
WIRE2 255 24 12  0 0  47 18  H -85
WIRE2 0 96 11  0 0  45 17  H 39 V -12
WIRE2 255 72 13  0 0  46 16  H -42 V -12
WIRE2 0 156 7  0 0  45 12  H 197 V -12
WIRE2 0 84 12  0 0  45 18  H 36 V -12 V -12 H 120
WIRE2 0 144 7  0 0  48 10  H 104 V 12 V 12 H 101
WIRE2 0 108 7  0 0  43 11  H 36 V -12
WIRE2 0 138 13  0 0  43 16  H 67 V -12 V -12 V -12 V -12
```
</details>

---

### Sample 263: manhattan_eval_00226

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00226.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00226_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4670 |
| DICE | 0.6367 |
| BOUNDARY_F1 | 0.5077 |
| SKELETON_F1 | 0.2945 |
| ASSD | 3.5978 |
| HD95 | 16.6991 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 207 9  0 0  49 12  H -254
WIRE2 0 117 12  0 0  49 14  H 221 V 15
WIRE2 0 222 8  0 0  49 10  H 216 V -15 V -15 V -15 V -15
WIRE2 255 162 10  0 0  49 13  H -219 V -15
WIRE2 0 102 7  0 0  43 12  H 40 V -15
WIRE2 0 192 13  0 0  45 15  H 229 V 15 V 15 H 25
WIRE2 0 132 10  0 0  48 16  H 40
WIRE2 0 42 10  0 0  46 13  H 34
WIRE2 0 12 12  0 0  46 15  H 53 V 15
WIRE2 0 72 7  0 0  49 13  H 25 V 15 V 15 H 23
WIRE2 0 57 13  0 0  48 16  H 48 V 15
WIRE2 255 87 7  0 0  47 11  H -130 V 15 H -27
WIRE2 0 177 13  0 0  45 16  H 21 V -15
WIRE2 255 147 11  0 0  43 14  H -13 V 15
WIRE2 0 27 7  0 0  47 10  H 26 V 15 H 44
WIRE2 255 237 9  0 0  47 14  H -25
WIRE2 255 117 7  0 0  45 11  H -223
WIRE2 0 21 7  0 0  46 13  H 19 V 15
WIRE2 255 12 8  0 0  46 11  H -16
WIRE2 0 147 10  0 0  48 13  H 31 V 15 V 15 H 173
WIRE2 255 102 8  0 0  43 10  H -178 V -15
```
</details>

---

### Sample 264: manhattan_eval_00227

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00227.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00227_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4829 |
| DICE | 0.6513 |
| BOUNDARY_F1 | 0.3883 |
| SKELETON_F1 | 0.3126 |
| ASSD | 4.3681 |
| HD95 | 17.2047 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 31 9  0 0  47 11  H 110
WIRE2 0 12 7  0 0  46 11  H 219 V 11
WIRE2 0 164 11  0 0  0 0  H 255
WIRE2 255 220 8  0 0  46 12  H -162
WIRE2 255 207 8  0 0  47 14  H -136
WIRE2 0 194 7  0 0  47 10  H 52
WIRE2 255 126 11  0 0  45 16  H -50
WIRE2 0 25 10  0 0  46 13  H 53
WIRE2 255 50 10  0 0  45 15  H -188 V -11
WIRE2 0 110 7  0 0  46 13  H 27 V -11 H 108
WIRE2 0 183 7  0 0  49 10  H 144 V 11
WIRE2 255 233 10  0 0  49 16  H -122
WIRE2 255 68 10  0 0  0 0  H -255
WIRE2 255 142 7  0 0  46 13  H -172
WIRE2 255 131 12  0 0  48 17  H -34
WIRE2 255 155 10  0 0  0 0  H -255
WIRE2 255 103 9  0 0  48 15  H -149 V 11
WIRE2 255 177 13  0 0  46 15  H -165
WIRE2 255 29 7  0 0  45 11  H -26
WIRE2 255 77 8  0 0  45 12  H -225 V 11
WIRE2 255 96 8  0 0  43 14  H -132 V 11 V 11 V 11 V 11 H -11
WIRE2 255 44 10  0 0  48 14  H -38 V -11
WIRE2 255 216 8  0 0  45 10  H -138
WIRE2 0 129 7  0 0  46 11  H 25 V -11
```
</details>

---

### Sample 265: manhattan_eval_00228

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00228.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00228_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3591 |
| DICE | 0.5285 |
| BOUNDARY_F1 | 0.4479 |
| SKELETON_F1 | 0.3490 |
| ASSD | 3.8564 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 172 8  0 0  0 0  H 137 V 16 H 118
WIRE2 255 60 12  0 0  0 0  H -255
WIRE2 0 12 10  0 0  48 13  H 255
WIRE2 0 108 8  0 0  46 10  H 30 V -16 H 183
WIRE2 0 220 9  0 0  49 14  H 215 V -16
WIRE2 0 156 13  0 0  45 16  H 96 V -16
WIRE2 255 44 7  0 0  49 10  H -223 V 16
WIRE2 255 140 11  0 0  45 14  H -110
WIRE2 0 28 7  0 0  45 13  H 25 V 16
WIRE2 255 188 9  0 0  49 15  H -30
WIRE2 0 124 7  0 0  42 10  H 32 V 16
WIRE2 0 76 7  0 0  48 11  H 119 V 16
WIRE2 0 92 8  0 0  43 10  H 14
WIRE2 0 236 12  0 0  45 14  H 66 V -16
```
</details>

---

### Sample 266: manhattan_eval_00229

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00229.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00229_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6509 |
| DICE | 0.7885 |
| BOUNDARY_F1 | 0.7209 |
| SKELETON_F1 | 0.6236 |
| ASSD | 2.3885 |
| HD95 | 12.1799 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 192 8  0 0  0 0  H 255
WIRE2 255 12 11  0 0  0 0  H -255
WIRE2 255 240 10  0 0  48 14  H -66
WIRE2 0 120 12  0 0  0 0  H 255
WIRE2 0 228 9  0 0  43 14  H 99 V 12
WIRE2 255 96 7  0 0  48 13  H -51
WIRE2 0 24 8  0 0  47 10  H 144
WIRE2 255 180 13  0 0  45 18  H -39 V -12
WIRE2 0 36 9  0 0  0 0  H 255
WIRE2 255 144 8  0 0  46 11  H -144
WIRE2 0 108 7  0 0  46 10  H 196 V -12
WIRE2 255 168 9  0 0  44 12  H -25 V -12
WIRE2 0 132 10  0 0  48 13  H 139
WIRE2 0 204 9  0 0  47 14  H 224 V 12
WIRE2 255 84 7  0 0  48 13  H -64 V 12
WIRE2 0 156 7  0 0  0 0  H 255
WIRE2 255 48 9  0 0  45 12  H -182 V -12
WIRE2 255 60 7  0 0  44 10  H -180 V -12
WIRE2 255 72 13  0 0  43 18  H -19 V -12 V -12 V -12 V -12 H -175
```
</details>

---

### Sample 267: manhattan_eval_00230

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00230.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00230_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6474 |
| DICE | 0.7860 |
| BOUNDARY_F1 | 0.6316 |
| SKELETON_F1 | 0.5185 |
| ASSD | 2.8915 |
| HD95 | 12.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 64 8  0 0  0 0  H -255
WIRE2 255 202 13  0 0  43 15  H -231
WIRE2 255 166 13  0 0  0 0  H -255
WIRE2 0 152 12  0 0  0 0  H 255
WIRE2 255 12 12  0 0  47 18  H -32 V 13
WIRE2 0 181 11  0 0  43 13  H 85
WIRE2 0 233 10  0 0  42 15  H 198 V -13 V -13 H 17
WIRE2 255 25 11  0 0  43 15  H -27
WIRE2 255 103 13  0 0  47 17  H -49
WIRE2 255 90 10  0 0  44 13  H -37 V 13
WIRE2 255 194 8  0 0  44 11  H -125 V -13
WIRE2 0 129 12  0 0  49 16  H 158
WIRE2 0 145 10  0 0  46 14  H 155
WIRE2 255 51 10  0 0  46 15  H -193 V 13 H -25
WIRE2 255 116 7  0 0  49 11  H -122 V -13
WIRE2 255 38 8  0 0  0 0  H -255
WIRE2 255 220 12  0 0  44 15  H -68 V 13 H -21
WIRE2 255 77 10  0 0  48 13  H -86 V 13
```
</details>

---

### Sample 268: manhattan_eval_00231

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00231.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00231_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3934 |
| DICE | 0.5647 |
| BOUNDARY_F1 | 0.5289 |
| SKELETON_F1 | 0.3462 |
| ASSD | 3.3969 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 162 12  0 0  0 0  H -171 V 15 H -84
WIRE2 255 177 11  0 0  47 16  H -131
WIRE2 0 207 10  0 0  46 15  H 27 V 15
WIRE2 255 237 7  0 0  42 11  H -194 V -15
WIRE2 0 117 13  0 0  44 16  H 202 V -15 V -15 H 21
WIRE2 255 132 8  0 0  48 11  H -56 V -15
WIRE2 0 87 9  0 0  49 12  H 145 V 15 V 15 V 15 V 15 H 109
WIRE2 0 102 10  0 0  43 13  H 185
WIRE2 255 27 13  0 0  44 18  H -124 V 15 H -68
WIRE2 255 42 10  0 0  43 14  H -27 V 15
WIRE2 255 12 9  0 0  48 13  H -185 V 15 V 15 V 15 H -38
WIRE2 255 147 10  0 0  49 13  H -203 V -15
WIRE2 0 72 8  0 0  44 12  H 95
WIRE2 255 192 10  0 0  47 14  H -29 V -15
WIRE2 255 57 9  0 0  43 13  H -18 V 15 V 15 V 15 V 15
WIRE2 0 222 9  0 0  48 13  H 25 V 15
```
</details>

---

### Sample 269: manhattan_eval_00232

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00232.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00232_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.6321 |
| DICE | 0.7746 |
| BOUNDARY_F1 | 0.7243 |
| SKELETON_F1 | 0.6755 |
| ASSD | 2.5024 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 12 8  0 0  0 0  H -255
WIRE2 255 202 11  0 0  47 14  H -129
WIRE2 255 177 10  0 0  47 13  H -158
WIRE2 0 29 12  0 0  0 0  H 255
WIRE2 255 63 10  0 0  0 0  H -255
WIRE2 255 132 7  0 0  43 12  H -161 V 17
WIRE2 0 148 10  0 0  47 13  H 120
WIRE2 255 97 11  0 0  44 17  H -39 V 17 H -213
WIRE2 255 114 8  0 0  44 13  H -41
WIRE2 255 221 9  0 0  48 14  H -158 V 17
WIRE2 255 165 10  0 0  46 14  H -128
WIRE2 255 233 13  0 0  43 18  H -55
WIRE2 255 46 12  0 0  49 15  H -185
WIRE2 255 80 13  0 0  44 17  H -176 V 17
```
</details>

---

### Sample 270: manhattan_eval_00233

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00233.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00233_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4755 |
| DICE | 0.6445 |
| BOUNDARY_F1 | 0.4474 |
| SKELETON_F1 | 0.3680 |
| ASSD | 3.3141 |
| HD95 | 14.1049 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 114 12  0 0  0 0  H 255
WIRE2 255 222 11  0 0  48 13  H -113
WIRE2 0 201 12  0 0  47 16  H 114
WIRE2 0 243 7  0 0  45 10  H 39 V -21
WIRE2 255 102 11  0 0  0 0  H -255
WIRE2 255 180 7  0 0  49 10  H -224 V -21 H -28
WIRE2 255 147 12  0 0  48 18  H -183
WIRE2 255 129 7  0 0  0 0  H -255
WIRE2 0 12 11  0 0  47 14  H 140 V 21
WIRE2 0 33 10  0 0  0 0  H 255
WIRE2 255 75 10  0 0  48 15  H -71
WIRE2 255 54 12  0 0  49 15  H -86
WIRE2 0 96 7  0 0  44 10  H 54 V -21
WIRE2 0 168 7  0 0  43 11  H 19 V -21 H 20
```
</details>

---

### Sample 271: manhattan_eval_00234

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00234.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00234_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.5548 |
| DICE | 0.7137 |
| BOUNDARY_F1 | 0.6627 |
| SKELETON_F1 | 0.6106 |
| ASSD | 2.7146 |
| HD95 | 16.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 165 10  0 0  48 13  H 186 V 21
WIRE2 0 75 11  0 0  44 15  H 100 V 21 H 73
WIRE2 255 12 13  0 0  45 18  H -131
WIRE2 255 54 13  0 0  46 17  H -164 V -21
WIRE2 255 186 9  0 0  49 11  H -182 V -21
WIRE2 0 222 9  0 0  44 14  H 86 V -21
WIRE2 255 117 9  0 0  45 15  H -41 V 21 V 21 V 21 V 21
WIRE2 0 243 10  0 0  0 0  H 255
WIRE2 0 201 9  0 0  49 13  H 152 V -21
WIRE2 0 33 13  0 0  48 15  H 50 V -21
WIRE2 255 138 9  0 0  43 12  H -72 V 21
WIRE2 0 192 9  0 0  43 14  H 31
WIRE2 255 96 13  0 0  46 16  H -41
```
</details>

---

### Sample 272: manhattan_eval_00235

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00235.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00235_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.3003 |
| DICE | 0.4618 |
| BOUNDARY_F1 | 0.4678 |
| SKELETON_F1 | 0.2263 |
| ASSD | 4.0819 |
| HD95 | 21.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 0 221 13  0 0  47 17  H 44
WIRE2 255 148 8  0 0  0 0  H -255
WIRE2 255 165 10  0 0  45 13  H -203 V 17
WIRE2 0 97 10  0 0  0 0  H 255
WIRE2 0 63 10  0 0  0 0  H 255
WIRE2 0 204 8  0 0  49 12  H 45
WIRE2 255 182 7  0 0  45 12  H -204
WIRE2 255 12 7  0 0  45 10  H -25 V 17
WIRE2 255 114 7  0 0  49 10  H -168 V -17
WIRE2 255 238 8  0 0  48 14  H -43
WIRE2 255 80 11  0 0  0 0  H -255
WIRE2 255 131 8  0 0  46 14  H -161 V -17
WIRE2 255 46 8  0 0  44 11  H -25 V -17
WIRE2 255 29 8  0 0  44 10  H -25 V 17
WIRE2 255 199 7  0 0  44 12  H -103
```
</details>

---

### Sample 273: manhattan_eval_00236

**Execution**: Success

| Input/GT | Output |
|----------|--------|
| ![GT](../data/dsl2_sem_v3/eval/manhattan/manhattan_eval_00236.png) | ![Out](dsl2_v3_synth_l2/rendered/manhattan_eval_00236_rendered.png) |

**Metrics:**

| Metric | Value |
|--------|-------|
| IOU | 0.4833 |
| DICE | 0.6516 |
| BOUNDARY_F1 | 0.6554 |
| SKELETON_F1 | 0.6451 |
| ASSD | 2.5924 |
| HD95 | 14.0000 |

<details>
<summary>Generated DSL</summary>

```
CANVAS 256 256
WIRE2 255 164 12  0 0  47 14  H -109 V -16
WIRE2 255 204 9  0 0  46 13  H -163 V -16
WIRE2 255 92 12  0 0  0 0  H -255
WIRE2 0 28 9  0 0  44 11  H 133
WIRE2 255 12 7  0 0  44 12  H -72 V 16 V 16 H -157
WIRE2 0 236 12  0 0  0 0  H 255
WIRE2 0 76 7  0 0  46 11  H 209 V -16
WIRE2 0 172 13  0 0  49 15  H 72
WIRE2 255 108 11  0 0  46 16  H -159 V -16
WIRE2 255 60 12  0 0  46 18  H -47
WIRE2 255 44 8  0 0  47 13  H -193 V -16
WIRE2 0 140 11  0 0  47 15  H 36 V -16
WIRE2 255 188 11  0 0  46 15  H -115 V -16
WIRE2 255 124 9  0 0  44 11  H -92
WIRE2 255 156 9  0 0  47 12  H -66
WIRE2 0 220 10  0 0  49 14  H 86
```
</details>

---

## Pattern-wise Analysis

| Pattern | Count | Mean IoU | Mean Dice | Mean BF1 | Mean SkF1 |
|---------|-------|----------|-----------|----------|-----------|
| VSTRIPE | 21 | 0.4547 | 0.5926 | 0.5597 | 0.3688 |
| HLINE | 15 | 0.7132 | 0.8114 | 0.7847 | 0.6626 |
| MANHATTAN | 237 | 0.5216 | 0.6787 | 0.5711 | 0.4575 |
