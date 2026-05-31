"""
Extract DSL code from results.json and save as individual .dsl files.
"""

import json
import argparse
from pathlib import Path


def extract_dsl_files(results_dir: str, output_subdir: str = "dsl"):
    """Extract DSL code from results.json and save as .dsl files."""
    results_path = Path(results_dir) / "results.json"
    
    if not results_path.exists():
        print(f"Error: {results_path} not found")
        return
    
    with open(results_path, 'r') as f:
        data = json.load(f)
    
    # Create output directory
    output_dir = Path(results_dir) / output_subdir
    output_dir.mkdir(parents=True, exist_ok=True)
    
    count = 0
    for sample in data.get('samples', []):
        # Get sample ID from image path
        image_path = sample.get('image_path', '')
        if not image_path:
            continue
        
        sample_id = Path(image_path).stem
        dsl_code = sample.get('generated_code', '')
        
        if dsl_code and sample.get('success', False):
            dsl_path = output_dir / f"{sample_id}.dsl"
            with open(dsl_path, 'w') as f:
                f.write(dsl_code)
            count += 1
    
    print(f"Extracted {count} DSL files to {output_dir}")


def main():
    parser = argparse.ArgumentParser(description='Extract DSL files from results.json')
    parser.add_argument('--results-dir', type=str, required=True,
                        help='Path to results directory containing results.json')
    parser.add_argument('--output-subdir', type=str, default='dsl',
                        help='Subdirectory name for DSL files (default: dsl)')
    args = parser.parse_args()
    
    extract_dsl_files(args.results_dir, args.output_subdir)


if __name__ == '__main__':
    main()
