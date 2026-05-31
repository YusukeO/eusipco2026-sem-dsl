"""Compute mean/std for paper_v10.tex Table 1 from existing per-sample results."""

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

CONDITIONS = {
    "Raw": ROOT / "results" / "dsl2_v3_3epoch_miic_raw256_fulldata" / "results.json",
    "Binary": ROOT / "results" / "dsl2_v3_3epoch_miic_binary_fulldata" / "results.json",
}

METRICS = [
    ("Mean IoU", "iou", 4),
    ("Mean Dice", "dice", 4),
    ("Mean BF1@2px", "bf1", 4),
    ("Mean SkF1@1px", "skel_f1", 4),
    ("Mean ASSD", "assd", 4),
    ("Mean HD95", "hd95", 4),
]

SUMMARY_MEAN_KEYS = {
    "iou": "mean_iou",
    "dice": "mean_dice",
    "bf1": "mean_bf1",
    "skel_f1": "mean_skel_f1",
    "assd": "mean_assd",
    "hd95": "mean_hd95",
}
SUMMARY_STD_KEYS = {"iou": "std_iou", "dice": "std_dice"}


def load_arrays(path: Path) -> tuple[dict[str, np.ndarray], dict, int, int]:
    with path.open() as f:
        data = json.load(f)
    samples = data["samples"]
    # Failed (non-executable) samples have no metric keys; means in summary.json are over
    # successful samples only, so we mirror that subset for std.
    arrays = {
        key: np.array([s[key] for s in samples if key in s], dtype=float)
        for _, key, _ in METRICS
    }
    n_successful = len(arrays["iou"])
    return arrays, data["summary"], len(samples), n_successful


def main() -> None:
    results: dict[str, dict[str, tuple[float, float]]] = {}
    sample_counts: dict[str, tuple[int, int]] = {}

    for cond, path in CONDITIONS.items():
        arrays, summary, n_total, n_succ = load_arrays(path)
        sample_counts[cond] = (n_total, n_succ)
        results[cond] = {}

        for _, key, _ in METRICS:
            arr = arrays[key]
            mean = float(arr.mean())
            std0 = float(arr.std(ddof=0))

            expected_mean = summary[SUMMARY_MEAN_KEYS[key]]
            assert np.isclose(mean, expected_mean, atol=1e-9), (
                f"{cond}/{key}: recomputed mean {mean} != summary {expected_mean}"
            )

            if key in SUMMARY_STD_KEYS:
                expected_std = summary[SUMMARY_STD_KEYS[key]]
                std1 = float(arr.std(ddof=1))
                if np.isclose(std0, expected_std, atol=1e-9):
                    chosen_ddof = 0
                elif np.isclose(std1, expected_std, atol=1e-9):
                    chosen_ddof = 1
                else:
                    raise AssertionError(
                        f"{cond}/{key}: neither ddof=0 ({std0}) nor ddof=1 ({std1}) matches "
                        f"summary std {expected_std}"
                    )
                print(f"[match] {cond} {key}: summary std uses ddof={chosen_ddof}")

            results[cond][key] = (mean, std0)

    out_path = ROOT / "results" / "table1_mean_std.txt"
    lines = []
    lines.append("# paper_v10.tex Table 1 — mean ± std (ddof=0)\n")
    b_tot, b_succ = sample_counts["Binary"]
    r_tot, r_succ = sample_counts["Raw"]
    lines.append(
        f"Binary: {b_succ}/{b_tot} successful samples    "
        f"Raw: {r_succ}/{r_tot} successful samples\n"
    )
    lines.append("(mean and std computed over successful samples only, matching summary.json)\n")
    lines.append("")
    lines.append("| Metric | Raw (mean ± std) | Binary (mean ± std) |")
    lines.append("|---|---|---|")
    for label, key, dp in METRICS:
        r_mean, r_std = results["Raw"][key]
        b_mean, b_std = results["Binary"][key]
        lines.append(
            f"| {label} | {r_mean:.{dp}f} ± {r_std:.{dp}f} | {b_mean:.{dp}f} ± {b_std:.{dp}f} |"
        )

    lines.append("")
    lines.append("## LaTeX rows (paste into paper_v10.tex Table 1)")
    for label, key, dp in METRICS:
        r_mean, r_std = results["Raw"][key]
        b_mean, b_std = results["Binary"][key]
        lines.append(
            f"{label} & {r_mean:.{dp}f} $\\pm$ {r_std:.{dp}f} & "
            f"\\textbf{{{b_mean:.{dp}f} $\\pm$ {b_std:.{dp}f}}} \\\\"
        )

    out_text = "\n".join(lines) + "\n"
    out_path.write_text(out_text)
    print()
    print(out_text)
    print(f"Written: {out_path}")


if __name__ == "__main__":
    main()
