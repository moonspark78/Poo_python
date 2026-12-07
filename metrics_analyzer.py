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
        "mean": round(statistics.mean(sorted_vals), 2),
        "median": round(statistics.median(sorted_vals), 2),
        "stdev": round(statistics.stdev(sorted_vals), 2) if len(sorted_vals) > 1 else 0.0,
    }
    
def main() -> None:
    sample_latencies_ms = [120.5, 98.2, 145.0, 110.8, 210.4, 102.3, 115.6]
    report = compute_summary(sample_latencies_ms)

    print("=== Latency Metrics Report ===")
    print(json.dumps(report, indent=4))
    
    if report["mean"] > 130.0:
        print("Status: WARNING - High average latency")
        
    else:
        print("Status: OK - Latency within threshold")
        
if __name__ == "__main__":
    main()