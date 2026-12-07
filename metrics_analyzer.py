import json
import statistics
from typing import Dict, List


def compute_summary(values: List[float]) -> Dict[str, float]:
    """Calculate basic statistical metrics for a list of numbers."""
    if not values:
        raise ValueError("The input list cannot be empty.")