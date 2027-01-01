"""Climatelab Monsoon Arrival Simulator

Monte Carlo simulation of monsoon arrival dates and seasonal rainfall outcomes

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 climatelab_monsoon_arrival_simulator.py
"""

import random
import statistics

OUTCOMES = [('Early arrival', 0.139, 88), ('Normal arrival', 0.206, 64), ('Late arrival', 0.236, 48), ('Very late arrival', 0.156, 51), ('Break period', 0.097, 24), ('Heavy spell', 0.166, 99)]  # (label, probability, value in mm)
TRIALS = 10000
TARGET = 64


def simulate(trials=TRIALS, seed=42):
    rng = random.Random(seed)
    labels = [o[0] for o in OUTCOMES]
    weights = [o[1] for o in OUTCOMES]
    values = {o[0]: o[2] for o in OUTCOMES}
    counts = {label: 0 for label in labels}
    results = []
    for _ in range(trials):
        pick = rng.choices(labels, weights=weights, k=1)[0]
        counts[pick] += 1
        results.append(values[pick])
    return counts, results


def percentile(sorted_values, pct):
    idx = min(len(sorted_values) - 1, int(pct / 100 * len(sorted_values)))
    return sorted_values[idx]


def main():
    print("Climatelab Monsoon Arrival Simulator")
    print(f"Simulating {TRIALS} trials of seasonal rainfall (mm)...")
    counts, results = simulate()
    for label, prob, value in OUTCOMES:
        print(f"  {label:<24} expected {prob*100:5.1f}%  observed "
              f"{counts[label]/TRIALS*100:5.1f}%  value {value} mm")
    ordered = sorted(results)
    print("-" * 60)
    print(f"Mean:   {statistics.mean(results):.2f} mm")
    print(f"Median: {statistics.median(results):.2f} mm")
    print(f"P10/P90: {percentile(ordered, 10)} / {percentile(ordered, 90)} mm")
    beat = sum(1 for r in results if r >= TARGET) / TRIALS * 100
    print(f"Probability of reaching {TARGET} mm or more: {beat:.1f}%")


if __name__ == "__main__":
    main()
