"""
Evaluate NetDSL Models on MIIC Real Images (RQ1-NetDSL)

Evaluate image-to-code generation on real SEM images.
Since we don't have ground truth DSL for real images, we only evaluate:
- Execution rate (ExecRate): percentage of valid DSL programs
- Generated DSL code

Author: Claude Code
Date: 2025-11-25
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List
from tqdm import tqdm

# Import NetDSL runtime
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.netdsl_runtime import render_program_netdsl, render_program_L0
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


class NetDSLCodeGenerator:
    """Wrapper for NetDSL code generation using LLaMA-Factory ChatModel."""

    def __init__(self, model_dir: str, dsl_level: str):
        """
        Args:
            model_dir: Path to trained model checkpoint
            dsl_level: "l1" or "l0"
        """
        self.dsl_level = dsl_level
        args = dict(
            model_name_or_path=model_dir,
            template="qwen3_vl_nothink",
            finetuning_type="full"
        )
        self.chat_model = ChatModel(args)

    def _collect_text(self, responses: List) -> str:
        """Collect response text from ChatModel responses."""
        parts = []
        for resp in responses:
            text = getattr(resp, "response_text", None)
            if text is None:
                text = str(resp)
            parts.append(text)
        return "".join(parts)

    def generate_dsl(self, image_path: Path) -> str:
        """Generate DSL code from an image."""
        if self.dsl_level == "l1":
            instruction = "You are given a binary SEM-like image. Generate the NetDSL-L1 program that reproduces this image."
        else:  # l0
            instruction = "You are given a binary SEM-like image. Generate the PixelDSL-L0 program (CANVAS/RECT/CIRCLE only) that reproduces this image."

        messages = [{"role": "user", "content": instruction}]
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))
        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code


def evaluate_sample(
    generator: NetDSLCodeGenerator,
    image_path: Path,
    dsl_level: str,
    output_dir: Path = None
) -> Dict:
    """
    Evaluate a single sample.

    Returns:
        Dictionary with keys: success, generated_code, error, rendered_path
    """
    result = {
        "image_path": str(image_path),
        "success": False,
        "generated_code": "",
        "error": None,
        "rendered_path": None
    }

    try:
        # Generate DSL code
        dsl_code = generator.generate_dsl(image_path)
        result["generated_code"] = dsl_code

        # Try to render code (to verify validity)
        if dsl_level == "l1":
            rendered_img = render_program_netdsl(dsl_code)
        else:  # l0
            rendered_img = render_program_L0(dsl_code)

        # Save rendered image if output_dir provided
        if output_dir:
            rendered_dir = output_dir / "rendered"
            rendered_dir.mkdir(parents=True, exist_ok=True)
            rendered_path = rendered_dir / f"{image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)
            result["rendered_path"] = str(rendered_path)

        result["success"] = True

    except Exception as e:
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate NetDSL model on MIIC real images (RQ1-NetDSL)"
    )
    parser.add_argument(
        "--model-dir",
        type=str,
        required=True,
        help="Path to trained model checkpoint directory"
    )
    parser.add_argument(
        "--dsl-level",
        type=str,
        required=True,
        choices=["l1", "l0"],
        help="DSL level: l1 (NetDSL-L1) or l0 (PixelDSL-L0)"
    )
    parser.add_argument(
        "--miic-root",
        type=str,
        required=True,
        help="Root directory of preprocessed MIIC images"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=None,
        help="Number of samples to evaluate (default: all)"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        required=True,
        help="Output directory for results"
    )
    parser.add_argument(
        "--save-rendered",
        action="store_true",
        help="Save rendered images"
    )

    args = parser.parse_args()

    # Setup paths
    miic_root = Path(args.miic_root)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("RQ1-NetDSL: MIIC Real Image Evaluation")
    print("=" * 60)
    print(f"Model: {args.model_dir}")
    print(f"DSL Level: {args.dsl_level.upper()}")
    print(f"Data: {miic_root}")
    print()

    # Load model
    print("Loading model...")
    generator = NetDSLCodeGenerator(args.model_dir, args.dsl_level)
    print("Model loaded successfully")
    print()

    # Get image files
    image_files = sorted(miic_root.glob("*.png"))
    if args.num_samples:
        image_files = image_files[:args.num_samples]

    print(f"Evaluating {len(image_files)} samples...")
    print()

    # Evaluate samples
    results = []
    save_dir = output_dir if args.save_rendered else None

    for img_path in tqdm(image_files, desc="Evaluating"):
        result = evaluate_sample(generator, img_path, args.dsl_level, save_dir)
        results.append(result)

    # Compute statistics
    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

    # Summary
    summary = {
        "model_dir": args.model_dir,
        "dsl_level": args.dsl_level,
        "miic_root": str(miic_root),
        "num_samples": len(results),
        "exec_rate": exec_rate,
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful)
    }

    # Save results
    results_json = output_dir / "results.json"
    with open(results_json, "w", encoding="utf-8") as f:
        json.dump({
            "summary": summary,
            "samples": results
        }, f, indent=2)

    summary_json = output_dir / "summary.json"
    with open(summary_json, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # Print summary
    print()
    print("=" * 60)
    print("Results:")
    print(f"  Total samples: {len(results)}")
    print(f"  Execution rate: {exec_rate:.2%} ({len(successful)}/{len(results)})")
    print()
    print(f"Results saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
