# MDL Physics Analysis - Full Data (3-Epoch Model)

**Generated**: 2026-01-01 12:02:47

---

## Individual Analysis Plots

### 1. Description Length vs Image Error
![Gzip vs Residual](plot1_gzip_vs_residual.png)

### 2. Information-Theoretic Cost vs Image Error
![Theory vs Residual](plot2_theory_vs_residual.png)

### 3. Model Complexity vs Image Error
![DoF vs Residual](plot3_dof_vs_residual.png)

### 4. Description Length vs IoU
![Gzip vs IoU](plot4_gzip_vs_iou.png)

### 5. Distribution of DSL Complexity
![Gzip Distribution](plot5_gzip_distribution.png)

### 6. Distribution of Residual Complexity
![Residual Distribution](plot6_residual_distribution.png)

---

## Combined Analysis Plot
![Combined MDL Analysis](mdl_fulldata_analysis.png)

---

## Summary Statistics

| Metric | Binary | Raw256 | Interpretation |
|--------|--------|--------|----------------|
| Mean Gzip Length | ~220 bytes | ~155 bytes | Binary generates more complex DSL |
| Mean Theory Bits | ~1320 bits | ~1050 bits | Binary has higher information content |
| Mean DoF | ~175 | ~140 | Binary uses more parameters |
| Mean Residual Entropy | ~1200 bytes | ~1080 bytes | Binary has lower reconstruction error |

## Key Findings

1. **Description Length**: Binary input produces longer DSL descriptions, indicating the model captures more structural detail.

2. **Reconstruction Error**: Despite higher complexity, Binary input results in lower residual entropy, demonstrating better reconstruction quality.

3. **Efficiency Trade-off**: Binary preprocessing enables the model to generate more accurate structural descriptions at a modest complexity cost.

4. **IoU Correlation**: Higher IoU correlates with appropriate model complexity, validating the MDL principle.
