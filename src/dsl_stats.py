"""
DSL analysis for post-hoc evaluation.
Computes per-sample DSL statistics as specified in EXTENDED_EVALUATIOM.md.
"""

import re
import hashlib
from typing import Optional

EPS = 1e-9


def is_numeric(tok: str) -> bool:
    """Check if token is a numeric value."""
    return bool(re.fullmatch(r"-?\d+(\.\d+)?", tok))


def count_digits(tok: str) -> int:
    """Count digits in a numeric token (excluding minus sign and decimal point)."""
    return len(re.sub(r"[^0-9]", "", tok))


def compute_features(src: str, dsl_level: str = "l2") -> dict:
    """
    Compute DSL features for a single sample.

    Args:
        src: DSL source code string
        dsl_level: One of "l2", "l1", "l0"

    Returns:
        Dictionary with DSL statistics
    """
    if src is None or src.strip() == "":
        return {
            'dsl_lines': 0,
            'dsl_chars': 0,
            'dsl_tokens': 0,
            'param_tokens': 0,
            'param_unique': 0,
            'param_digits': 0,
            'param_ratio_tokens': 0.0,
            'param_ratio_chars': 0.0,
            'struct_tokens': 0,
            'template_str': "",
            'template_hash': "",
            # Command counts
            'n_canvas': 0,
            'n_rect': 0,
            'n_circle': 0,
            'n_setw': 0,
            'n_wire': 0,
            'n_wire2': 0,
            'n_hstripe': 0,
            'n_vstripe': 0,
            'n_hstripe_array': 0,
            'n_vstripe_array': 0,
            'n_dogbone_h': 0,
            'n_dogbone_v': 0,
            'n_via': 0,
            'n_hbus2': 0,
        }

    lines = src.strip().split('\n')

    # Filter out empty lines and comments
    code_lines = []
    for line in lines:
        line_stripped = line.strip()
        if line_stripped and not line_stripped.startswith('#'):
            # Remove inline comments
            if '#' in line_stripped:
                line_stripped = line_stripped[:line_stripped.index('#')].strip()
            if line_stripped:
                code_lines.append(line_stripped)

    dsl_lines = len(code_lines)
    dsl_chars = len(src)

    # Tokenize
    all_tokens = []
    for line in code_lines:
        all_tokens.extend(line.split())

    dsl_tokens = len(all_tokens)

    # Numeric analysis
    numeric_tokens = [tok for tok in all_tokens if is_numeric(tok)]
    param_tokens = len(numeric_tokens)
    param_unique = len(set(numeric_tokens))
    param_digits = sum(count_digits(tok) for tok in numeric_tokens)

    param_ratio_tokens = param_tokens / (dsl_tokens + EPS)
    param_ratio_chars = param_digits / (dsl_chars + EPS)
    struct_tokens = dsl_tokens - param_tokens

    # Template (replace numeric tokens with <N>)
    template_tokens = ["<N>" if is_numeric(tok) else tok for tok in all_tokens]
    template_str = " ".join(template_tokens)
    template_hash = hashlib.sha1(template_str.encode()).hexdigest()[:12]

    # Command counts (count first token of each line)
    cmd_counts = {
        'n_canvas': 0,
        'n_rect': 0,
        'n_circle': 0,
        'n_setw': 0,
        'n_wire': 0,
        'n_wire2': 0,
        'n_hstripe': 0,
        'n_vstripe': 0,
        'n_hstripe_array': 0,
        'n_vstripe_array': 0,
        'n_dogbone_h': 0,
        'n_dogbone_v': 0,
        'n_via': 0,
        'n_hbus2': 0,
    }

    for line in code_lines:
        toks = line.split()
        if not toks:
            continue
        cmd = toks[0].upper()
        if cmd == 'CANVAS':
            cmd_counts['n_canvas'] += 1
        elif cmd == 'RECT':
            cmd_counts['n_rect'] += 1
        elif cmd == 'CIRCLE':
            cmd_counts['n_circle'] += 1
        elif cmd == 'SETW':
            cmd_counts['n_setw'] += 1
        elif cmd == 'WIRE':
            cmd_counts['n_wire'] += 1
        elif cmd == 'WIRE2':
            cmd_counts['n_wire2'] += 1
        elif cmd == 'HSTRIPE':
            cmd_counts['n_hstripe'] += 1
        elif cmd == 'VSTRIPE':
            cmd_counts['n_vstripe'] += 1
        elif cmd == 'HSTRIPE_ARRAY':
            cmd_counts['n_hstripe_array'] += 1
        elif cmd == 'VSTRIPE_ARRAY':
            cmd_counts['n_vstripe_array'] += 1
        elif cmd == 'DOGBONE_H':
            cmd_counts['n_dogbone_h'] += 1
        elif cmd == 'DOGBONE_V':
            cmd_counts['n_dogbone_v'] += 1
        elif cmd == 'VIA':
            cmd_counts['n_via'] += 1
        elif cmd == 'HBUS2':
            cmd_counts['n_hbus2'] += 1

    return {
        'dsl_lines': dsl_lines,
        'dsl_chars': dsl_chars,
        'dsl_tokens': dsl_tokens,
        'param_tokens': param_tokens,
        'param_unique': param_unique,
        'param_digits': param_digits,
        'param_ratio_tokens': param_ratio_tokens,
        'param_ratio_chars': param_ratio_chars,
        'struct_tokens': struct_tokens,
        'template_str': template_str,
        'template_hash': template_hash,
        **cmd_counts,
    }


def extract_param_vector(src: str) -> list:
    """
    Extract numeric parameter vector from DSL code.
    Used for template grouping and variance analysis.
    """
    if src is None or src.strip() == "":
        return []

    all_tokens = src.split()
    return [float(tok) for tok in all_tokens if is_numeric(tok)]


def compute_deviation_from_mean(feature_vec: list, mean_vec: list, std_vec: list) -> float:
    """
    Compute z-score based deviation from mean feature vector.

    Args:
        feature_vec: [dsl_lines, dsl_chars, param_tokens, param_digits, param_unique]
        mean_vec: Mean of each feature
        std_vec: Std of each feature

    Returns:
        sqrt(sum((f-mu)/sigma)^2)
    """
    if len(feature_vec) != len(mean_vec) or len(feature_vec) != len(std_vec):
        return float('nan')

    z_sq_sum = 0.0
    for f, mu, sigma in zip(feature_vec, mean_vec, std_vec):
        z = (f - mu) / (sigma + EPS)
        z_sq_sum += z * z

    return z_sq_sum ** 0.5


def compute_template_group_stats(samples: list) -> dict:
    """
    Compute within-template group statistics.

    Args:
        samples: List of dicts with 'template_hash' and 'param_vec' keys

    Returns:
        Dictionary mapping template_hash to stats:
        - count: number of samples
        - param_var_mean: mean variance across parameters
        - param_std_mean: mean std across parameters
    """
    from collections import defaultdict
    import numpy as np

    groups = defaultdict(list)
    for s in samples:
        h = s.get('template_hash', '')
        pv = s.get('param_vec', [])
        if h and pv:
            groups[h].append(pv)

    result = {}
    for h, vecs in groups.items():
        n = len(vecs)
        if n < 2:
            result[h] = {
                'count': n,
                'param_var_mean': float('nan'),
                'param_std_mean': float('nan'),
            }
            continue

        # Make sure all vectors have same length
        lens = [len(v) for v in vecs]
        if len(set(lens)) != 1:
            result[h] = {
                'count': n,
                'param_var_mean': float('nan'),
                'param_std_mean': float('nan'),
            }
            continue

        X = np.array(vecs)
        var = X.var(axis=0, ddof=1)
        result[h] = {
            'count': n,
            'param_var_mean': float(var.mean()),
            'param_std_mean': float(np.sqrt(var).mean()),
        }

    return result


def compute_within_group_deviation(param_vec: list, group_mean: list, group_var: list) -> float:
    """
    Compute diagonal Mahalanobis-like deviation within template group.

    Args:
        param_vec: Parameter vector for this sample
        group_mean: Mean of group
        group_var: Variance of group (per dimension)

    Returns:
        sqrt(mean((x-mu)^2 / var))
    """
    import numpy as np

    if len(param_vec) != len(group_mean) or len(param_vec) != len(group_var):
        return float('nan')

    pv = np.array(param_vec)
    mu = np.array(group_mean)
    var = np.array(group_var)

    z = (pv - mu) / (np.sqrt(var) + EPS)
    return float(np.sqrt(np.mean(z ** 2)))
