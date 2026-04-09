#!/usr/bin/env python3
"""
Convergence statistical test for cross-cultural fire management parameters.

Tests whether independent cultures converge on equivalent fire regimes
at rates exceeding chance. Uses permutation-based null model.

Author: Elliot Allan
Project: Convergent Fire Management Paper
"""

import json
import numpy as np
from pathlib import Path
from itertools import combinations
from scipy import stats
import warnings

# ─────────────────────────────────────────────────────────────────────
# 1. PARAMETER SPACE DEFINITIONS
# ─────────────────────────────────────────────────────────────────────

# Full range of possible values for each fire management parameter.
# These define the "universe" against which convergence is measured.

PARAMETER_SPACES = {
    "timing": {
        "type": "categorical",
        "categories": ["early_dry", "mid_dry", "late_dry", "wet_season"],
        "description": "Season of burning relative to dry season",
    },
    "intensity": {
        "type": "ordinal",
        "categories": ["low", "moderate", "high"],
        "description": "Fire intensity (ordinal). Quantitative range: 0-10000 kW/m",
        "quantitative_range": (0, 10000),  # kW/m
    },
    "patch_size_ha": {
        "type": "continuous_log",
        "range": (0.01, 10000),  # hectares, log scale
        "description": "Mean area burned per fire event",
    },
    "pattern": {
        "type": "categorical",
        "categories": ["mosaic", "strip", "broadcast", "ring", "other"],
        "description": "Spatial pattern of burning",
    },
    "rotation_years": {
        "type": "continuous",
        "range": (1, 50),
        "description": "Return interval in years for the same patch",
    },
}

# Observability ratings: time lag between fire event and ecological feedback
# Used for the observability prediction test (Thread 5, item 5)
OBSERVABILITY = {
    "timing": {
        "feedback_lag_description": "Vegetation response within weeks; animal movement within days",
        "lag_weeks": 2,
        "rating": 5,  # most observable
    },
    "intensity": {
        "feedback_lag_description": "Fire behaviour immediately visible; survival of target species within days",
        "lag_weeks": 0.5,
        "rating": 5,
    },
    "patch_size_ha": {
        "feedback_lag_description": "Animal return patterns within months; regrowth visible within weeks",
        "lag_weeks": 8,
        "rating": 4,
    },
    "pattern": {
        "feedback_lag_description": "Animal use of mosaic edges within weeks; diversity effects over months",
        "lag_weeks": 6,
        "rating": 4,
    },
    "rotation_years": {
        "feedback_lag_description": "Fuel accumulation visible over 1-3 years; species composition over years",
        "lag_weeks": 78,  # ~1.5 years
        "rating": 2,
    },
}


# ─────────────────────────────────────────────────────────────────────
# 2. DATA LOADING
# ─────────────────────────────────────────────────────────────────────

def load_culture_data(data_dir: Path) -> dict:
    """Load all culture datasets and return as dict of culture_name -> list of studies."""
    cultures = {}
    for f in sorted(data_dir.glob("*.json")):
        with open(f) as fh:
            data = json.load(fh)
        culture_name = f.stem
        # Handle both flat arrays and nested structures
        if isinstance(data, list):
            cultures[culture_name] = data
        elif isinstance(data, dict) and "studies" in data:
            cultures[culture_name] = data["studies"]
        else:
            # Try to flatten any nested structure
            studies = []
            for key, val in data.items():
                if isinstance(val, list):
                    studies.extend(val)
            cultures[culture_name] = studies if studies else [data]
    return cultures


def extract_parameter(studies: list, param: str) -> list:
    """Extract all non-null values of a parameter from a list of study dicts."""
    values = []
    for s in studies:
        v = s.get(param)
        if v is not None and v != "" and v != "unknown":
            values.append(v)
    return values


# ─────────────────────────────────────────────────────────────────────
# 3. CONVERGENCE INDEX COMPUTATION
# ─────────────────────────────────────────────────────────────────────

def categorical_convergence(culture_values: dict, categories: list) -> dict:
    """
    Compute convergence for a categorical parameter.

    For each culture, find the modal category.
    Convergence = fraction of cultures sharing the same mode.

    Also compute: probability that N random cultures would all pick the same
    category if sampling uniformly from `categories`.
    """
    modes = {}
    for culture, values in culture_values.items():
        if not values:
            continue
        # Find mode
        from collections import Counter
        counts = Counter(values)
        modes[culture] = counts.most_common(1)[0][0]

    if len(modes) < 2:
        return {"convergence_index": None, "reason": "insufficient data"}

    # Count how many cultures share the most common mode
    mode_counts = Counter(modes.values())
    most_common_mode, max_count = mode_counts.most_common(1)[0]
    n_cultures = len(modes)

    # Convergence index: fraction of cultures on the modal value
    convergence = max_count / n_cultures

    # Null probability: if each culture independently picks from k categories uniformly
    k = len(categories)
    # P(all N cultures pick the same category) = k * (1/k)^N = k^(1-N)
    p_all_same = k ** (1 - n_cultures) if n_cultures > 1 else 1.0

    return {
        "convergence_index": convergence,
        "converged_value": most_common_mode,
        "modes_by_culture": modes,
        "n_cultures": n_cultures,
        "n_categories": k,
        "p_null_all_same": p_all_same,
    }


def continuous_convergence(culture_values: dict, param_range: tuple, log_scale: bool = False) -> dict:
    """
    Compute convergence for a continuous parameter.

    Between-culture variance vs total possible variance.
    Convergence index = 1 - (between-culture SD / total possible SD).
    """
    # Compute each culture's median
    medians = {}
    for culture, values in culture_values.items():
        nums = []
        for v in values:
            try:
                nums.append(float(v))
            except (ValueError, TypeError):
                continue
        if nums:
            if log_scale:
                medians[culture] = np.exp(np.median(np.log(nums)))
            else:
                medians[culture] = np.median(nums)

    if len(medians) < 2:
        return {"convergence_index": None, "reason": "insufficient data"}

    median_values = list(medians.values())

    # Between-culture variance
    if log_scale:
        log_vals = np.log(median_values)
        between_sd = np.std(log_vals, ddof=0)
        total_sd = (np.log(param_range[1]) - np.log(param_range[0])) / (2 * np.sqrt(3))
    else:
        between_sd = np.std(median_values, ddof=0)
        total_sd = (param_range[1] - param_range[0]) / (2 * np.sqrt(3))

    # Convergence: 1 when cultures are identical, 0 when spread across full range
    convergence = max(0, 1 - (between_sd / total_sd)) if total_sd > 0 else None

    return {
        "convergence_index": convergence,
        "medians_by_culture": medians,
        "between_culture_sd": float(between_sd),
        "total_possible_sd": float(total_sd),
        "n_cultures": len(medians),
    }


# ─────────────────────────────────────────────────────────────────────
# 4. NULL MODEL (PERMUTATION TEST)
# ─────────────────────────────────────────────────────────────────────

def null_model_categorical(n_cultures: int, n_categories: int, n_iterations: int = 10000) -> np.ndarray:
    """
    Generate null distribution of convergence indices for categorical parameters.

    Each iteration: assign each culture a random category, compute convergence.
    Returns array of null convergence values.
    """
    rng = np.random.default_rng(42)
    null_convergences = np.zeros(n_iterations)

    for i in range(n_iterations):
        random_modes = rng.integers(0, n_categories, size=n_cultures)
        from collections import Counter
        counts = Counter(random_modes.tolist())
        max_count = counts.most_common(1)[0][1]
        null_convergences[i] = max_count / n_cultures

    return null_convergences


def null_model_continuous(n_cultures: int, param_range: tuple, n_iterations: int = 10000,
                          log_scale: bool = False) -> np.ndarray:
    """
    Generate null distribution of convergence indices for continuous parameters.

    Each iteration: assign each culture a random median from the full range,
    compute the convergence index.
    """
    rng = np.random.default_rng(42)
    null_convergences = np.zeros(n_iterations)

    if log_scale:
        low, high = np.log(param_range[0]), np.log(param_range[1])
        total_sd = (high - low) / (2 * np.sqrt(3))
    else:
        low, high = param_range
        total_sd = (high - low) / (2 * np.sqrt(3))

    for i in range(n_iterations):
        random_medians = rng.uniform(low, high, size=n_cultures)
        between_sd = np.std(random_medians, ddof=0)
        null_convergences[i] = max(0, 1 - (between_sd / total_sd)) if total_sd > 0 else 0

    return null_convergences


def compute_p_value(observed: float, null_distribution: np.ndarray) -> float:
    """Empirical p-value: fraction of null values >= observed."""
    return float(np.mean(null_distribution >= observed))


# ─────────────────────────────────────────────────────────────────────
# 5. OBSERVABILITY PREDICTION TEST
# ─────────────────────────────────────────────────────────────────────

def observability_test(convergence_results: dict) -> dict:
    """
    Test prediction: convergence should correlate with observability.

    Spearman rank correlation between convergence index and observability rating.
    """
    params = []
    conv_values = []
    obs_values = []

    for param, result in convergence_results.items():
        if result.get("convergence_index") is not None and param in OBSERVABILITY:
            params.append(param)
            conv_values.append(result["convergence_index"])
            obs_values.append(OBSERVABILITY[param]["rating"])

    if len(params) < 3:
        return {"test": "observability_correlation", "result": "insufficient parameters"}

    rho, p_value = stats.spearmanr(obs_values, conv_values)

    return {
        "test": "observability_correlation",
        "parameters": params,
        "convergence_values": conv_values,
        "observability_ratings": obs_values,
        "spearman_rho": float(rho),
        "p_value": float(p_value),
        "prediction_supported": rho > 0 and p_value < 0.05,
        "interpretation": (
            "Positive correlation supports the prediction that cultures converge "
            "more on parameters with faster ecological feedback."
            if rho > 0 else
            "No positive correlation found — prediction not supported."
        ),
    }


# ─────────────────────────────────────────────────────────────────────
# 6. MAIN ANALYSIS PIPELINE
# ─────────────────────────────────────────────────────────────────────

def run_convergence_analysis(data_dir: Path, output_dir: Path, n_iterations: int = 10000):
    """Run the full convergence analysis pipeline."""

    print("=" * 70)
    print("CONVERGENT FIRE MANAGEMENT — STATISTICAL ANALYSIS")
    print("=" * 70)

    # Load data
    print("\n1. Loading culture datasets...")
    cultures = load_culture_data(data_dir)
    print(f"   Loaded {len(cultures)} cultures: {list(cultures.keys())}")
    for name, studies in cultures.items():
        print(f"   - {name}: {len(studies)} studies")

    # Extract parameters by culture
    print("\n2. Extracting parameters...")
    results = {}

    for param, space in PARAMETER_SPACES.items():
        print(f"\n   --- {param} ---")

        # Extract values for each culture
        culture_values = {}
        for culture, studies in cultures.items():
            values = extract_parameter(studies, param)
            if values:
                culture_values[culture] = values
                print(f"   {culture}: {len(values)} values — {values[:5]}{'...' if len(values) > 5 else ''}")

        if len(culture_values) < 2:
            print(f"   SKIP: fewer than 2 cultures have data for {param}")
            results[param] = {"convergence_index": None, "reason": "insufficient cultures with data"}
            continue

        # Compute convergence
        if space["type"] == "categorical":
            result = categorical_convergence(culture_values, space["categories"])
            if result["convergence_index"] is not None:
                null_dist = null_model_categorical(
                    result["n_cultures"], result["n_categories"], n_iterations
                )
                result["p_value"] = compute_p_value(result["convergence_index"], null_dist)
                result["null_mean"] = float(np.mean(null_dist))
                result["null_sd"] = float(np.std(null_dist))

        elif space["type"] == "ordinal":
            # Treat ordinal as categorical for convergence test
            result = categorical_convergence(culture_values, space["categories"])
            if result["convergence_index"] is not None:
                null_dist = null_model_categorical(
                    result["n_cultures"], result["n_categories"], n_iterations
                )
                result["p_value"] = compute_p_value(result["convergence_index"], null_dist)
                result["null_mean"] = float(np.mean(null_dist))
                result["null_sd"] = float(np.std(null_dist))

        elif space["type"] in ("continuous", "continuous_log"):
            log_scale = space["type"] == "continuous_log"
            result = continuous_convergence(culture_values, space["range"], log_scale)
            if result["convergence_index"] is not None:
                null_dist = null_model_continuous(
                    result["n_cultures"], space["range"], n_iterations, log_scale
                )
                result["p_value"] = compute_p_value(result["convergence_index"], null_dist)
                result["null_mean"] = float(np.mean(null_dist))
                result["null_sd"] = float(np.std(null_dist))

        result["parameter"] = param
        results[param] = result

        if result.get("convergence_index") is not None:
            print(f"   Convergence index: {result['convergence_index']:.3f}")
            print(f"   p-value: {result.get('p_value', 'N/A')}")

    # Observability prediction test
    print("\n3. Observability prediction test...")
    obs_result = observability_test(results)
    print(f"   Spearman rho: {obs_result.get('spearman_rho', 'N/A')}")
    print(f"   p-value: {obs_result.get('p_value', 'N/A')}")
    print(f"   Prediction supported: {obs_result.get('prediction_supported', 'N/A')}")

    # Save results
    output_dir.mkdir(parents=True, exist_ok=True)

    output = {
        "metadata": {
            "n_cultures": len(cultures),
            "culture_names": list(cultures.keys()),
            "n_iterations": n_iterations,
            "studies_per_culture": {k: len(v) for k, v in cultures.items()},
        },
        "parameter_convergence": results,
        "observability_test": obs_result,
    }

    output_path = output_dir / "convergence_results.json"
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n4. Results saved to {output_path}")

    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    sig_count = 0
    for param, result in results.items():
        ci = result.get("convergence_index")
        pv = result.get("p_value")
        if ci is not None:
            sig = "***" if pv and pv < 0.001 else "**" if pv and pv < 0.01 else "*" if pv and pv < 0.05 else ""
            print(f"   {param:20s}  CI={ci:.3f}  p={pv:.4f}  {sig}")
            if pv and pv < 0.05:
                sig_count += 1
        else:
            print(f"   {param:20s}  insufficient data")

    print(f"\n   {sig_count} of {len(results)} parameters show significant convergence (p < 0.05)")
    print("=" * 70)

    return output


# ─────────────────────────────────────────────────────────────────────
# 7. ENTRY POINT
# ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    base = Path(__file__).parent.parent
    data_dir = base / "data"
    output_dir = base / "analysis"

    if not data_dir.exists() or not list(data_dir.glob("*.json")):
        print("ERROR: No data files found in", data_dir)
        print("Run data compilation threads first (Threads 1-4)")
    else:
        run_convergence_analysis(data_dir, output_dir, n_iterations=10000)
