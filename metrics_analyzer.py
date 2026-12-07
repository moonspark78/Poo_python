import json
import statistics
from typing import Dict, List


def compute_summary(values: List[float]) -> Dict[str, float]:
    """Calculate basic statistical metrics for a list of numbers."""
    if not values:
        raise ValueError("The input list cannot be empty.")
sorted_vals = sorted(values)
    return {
        "count": len(sorted_vals),
        "min": sorted_vals[0],
        "max": sorted_vals[-1],