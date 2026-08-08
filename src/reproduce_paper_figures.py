"""
Reproduce the specific MIIC images shown in Fig. 4 of the paper.

Two modes:

  render-only  No GPU, no model. Re-renders the DSL programs shipped in
               paper_samples/ and checks them pixel-for-pixel against the
               rendered PNGs used in the paper. Verifies the DSL runtime.

  full         Loads the fine-tuned VLM, re-runs inference on the six input
               images under both conditions (binary / raw-resized), renders the
               generated DSL and re-computes the metrics.

Both modes finish by writing a 4-column contact sheet with the same column
order as the paper: input (raw) | input (binary) | output (raw) | output (binary).

Usage:
    python -m src.reproduce_paper_figures --mode render-only
    python -m src.reproduce_paper_figures --mode full \
        --model-dir utsubo12/qwen3-vl-8b-netdsl-l2
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.dsl2_runtime import render_program_l2

REPO = Path(__file__).resolve().parent.parent
SAMPLES = REPO / "paper_samples/fig3_qualitative"

# Fig. 4 row order in the paper.
SAMPLE_IDS = ["test_normal_00169", "test_normal_00721", "test_normal_00057",
              "test_normal_00758", "test_normal_00686", "test_normal_00692"]

BINARIZE_THRESHOLD = 96
CANVAS = (256, 256)

# The exact instruction used for training and for every number in the paper.
INSTRUCTION = """You are given a binary SEM-like image. Generate the NetDSL-L2 program that reproduces this image.

NetDSL-L2 Syntax:
- CANVAS W H: Set canvas size (256x256)
- WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments: Manhattan wiring with optional dogbone caps
  - x0, y0: start position
  - base_w: line width
  - cap_s_len, cap_s_w: start cap length and width (0 for none)
  - cap_e_len, cap_e_w: end cap length and width (0 for none)
  - segments: H length or V length sequence
- VIA x y r: Circle at (x,y) with radius r"""


def sample_dir(sid: str) -> Path:
    return SAMPLES / f"row{SAMPLE_IDS.index(sid) + 1}_{sid}"


def binarize(src: Path) -> Image.Image:
    """The paper's preprocessing: LANCZOS resize to 256x256, then global threshold."""
    img = Image.open(src).convert("L").resize(CANVAS, Image.LANCZOS)
    return Image.fromarray(
        np.where(np.array(img) > BINARIZE_THRESHOLD, 255, 0).astype(np.uint8), mode="L")


def iou_dice(pred: Image.Image, gt: Image.Image):
    p = np.array(pred.convert("L")) > 127
    g = np.array(gt.convert("L")) > 127
    inter, union = (p & g).sum(), (p | g).sum()
    return (inter / union if union else 0.0,
            2 * inter / (p.sum() + g.sum()) if (p.sum() + g.sum()) else 0.0)


def contact_sheet(rows, out_path: Path) -> None:
    """4-column grid matching the paper's Fig. 4 layout."""
    cell, pad = 256, 4
    sheet = Image.new("L", (4 * cell + 5 * pad, len(rows) * (cell + pad) + pad), 255)
    for r, imgs in enumerate(rows):
        for c, im in enumerate(imgs):
            if im is not None:
                sheet.paste(im.convert("L").resize((cell, cell), Image.NEAREST),
                            (pad + c * (cell + pad), pad + r * (cell + pad)))
    sheet.save(out_path)
    print(f"\ncontact sheet -> {out_path}")


def run_render_only(out_dir: Path) -> int:
    print("Mode: render-only (no GPU). Re-rendering the DSL shipped in paper_samples/.\n")
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, failures = [], 0

    for sid in SAMPLE_IDS:
        d = sample_dir(sid)
        raw_in = Image.open(d / "02_input_raw_resized256.png")
        bin_in = Image.open(d / "03_input_binary_thr96.png")

        # The binarization is itself reproducible from the original image.
        redone = binarize(d / "01_input_original.jpg")
        bin_ok = np.array_equal(np.array(redone), np.array(bin_in.convert("L")))

        out_imgs = {}
        for cond, dsl_f, ref_f in (
            ("raw", "05_pred_from_raw.dsl", "06_pred_from_raw_rendered.png"),
            ("binary", "07_pred_from_binary.dsl", "08_pred_from_binary_rendered.png"),
        ):
            rendered = render_program_l2((d / dsl_f).read_text())
            reference = Image.open(d / ref_f)
            match = np.array_equal(np.array(rendered.convert("L")),
                                   np.array(reference.convert("L")))
            out_imgs[cond] = rendered
            if not match:
                failures += 1
            print(f"  {sid} [{cond:6s}] render == paper figure: {'OK' if match else 'MISMATCH'}")

        gt = Image.open(d / "04_ground_truth.png")
        b_iou, b_dice = iou_dice(out_imgs["binary"], gt)
        r_iou, r_dice = iou_dice(out_imgs["raw"], gt)
        stored = json.loads((d / "metrics.json").read_text())
        print(f"  {sid} binarization reproduces shipped GT: {'OK' if bin_ok else 'MISMATCH'}")
        print(f"  {sid} IoU  binary={b_iou:.4f} (stored {stored['binary_input']['iou']:.4f})"
              f"  raw={r_iou:.4f} (stored {stored['raw_input']['iou']:.4f})\n")
        if not bin_ok:
            failures += 1

        rows.append([raw_in, bin_in, out_imgs["raw"], out_imgs["binary"]])

    contact_sheet(rows, out_dir / "reproduced_figure4.png")
    print("RESULT:", "all checks passed" if failures == 0 else f"{failures} check(s) failed")
    return 1 if failures else 0


def run_full(model_dir: str, binary_dir: Path, raw_dir: Path, out_dir: Path) -> int:
    from llamafactory.chat import ChatModel

    print(f"Mode: full inference with {model_dir}\n")
    out_dir.mkdir(parents=True, exist_ok=True)
    chat = ChatModel(dict(model_name_or_path=model_dir,
                          template="qwen3_vl_nothink", finetuning_type="full"))

    rows, summary = [], {}
    for sid in SAMPLE_IDS:
        d = sample_dir(sid)

        bin_path = binary_dir / f"{sid}.png"
        if not bin_path.exists():                       # derive it if not supplied
            bin_path = out_dir / f"{sid}_binary.png"
            binarize(raw_dir / f"{sid}.jpg").save(bin_path)

        raw_path = out_dir / f"{sid}_raw256.png"
        Image.open(raw_dir / f"{sid}.jpg").convert("L") \
             .resize(CANVAS, Image.LANCZOS).save(raw_path)

        gt = Image.open(d / "04_ground_truth.png")
        entry, imgs = {}, {}
        for cond, path in (("raw", raw_path), ("binary", bin_path)):
            dsl = "".join(str(getattr(r, "response_text", r))
                          for r in chat.chat([{"role": "user", "content": INSTRUCTION}],
                                             images=[str(path)]))
            (out_dir / f"{sid}_{cond}.dsl").write_text(dsl)
            try:
                img = render_program_l2(dsl)
                img.save(out_dir / f"{sid}_{cond}_rendered.png")
                iou, dice = iou_dice(img, gt)
                entry[cond] = {"iou": iou, "dice": dice, "executable": True}
            except Exception as e:                       # non-executable DSL
                img, entry[cond] = None, {"executable": False, "error": str(e)}
            imgs[cond] = img

        stored = json.loads((d / "metrics.json").read_text())
        for cond in ("raw", "binary"):
            ref = (stored[f"{cond}_input"] or {}).get("iou")
            got = entry[cond].get("iou")
            note = f" (paper: {ref:.4f})" if ref is not None else ""
            print(f"  {sid} [{cond:6s}] IoU="
                  f"{f'{got:.4f}' if got is not None else 'n/a':>8}{note}")
        summary[sid] = entry
        rows.append([Image.open(raw_path), Image.open(bin_path),
                     imgs["raw"], imgs["binary"]])

    (out_dir / "reproduction_summary.json").write_text(json.dumps(summary, indent=2))
    contact_sheet(rows, out_dir / "reproduced_figure4.png")
    print("\nNOTE: generation is sampling-based, so DSL text and metrics will vary slightly\n"
          "between runs. Expect binary IoU > raw IoU on all six samples.")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", choices=["render-only", "full"], default="render-only")
    p.add_argument("--model-dir", default="utsubo12/qwen3-vl-8b-netdsl-l2")
    p.add_argument("--binary-dir", type=Path,
                   default=REPO / "data/miic_iad/preprocessed_thr96_normal")
    p.add_argument("--raw-dir", type=Path, default=REPO / "data/miic_iad/normal_img")
    p.add_argument("--output-dir", type=Path, default=REPO / "results/paper_figure_repro")
    a = p.parse_args()

    if a.mode == "render-only":
        return run_render_only(a.output_dir)
    return run_full(a.model_dir, a.binary_dir, a.raw_dir, a.output_dir)


if __name__ == "__main__":
    raise SystemExit(main())
