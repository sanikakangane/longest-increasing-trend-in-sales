"""
benchmark.py
Times both algorithms on IDENTICAL random inputs, saves a CSV table and a graph.
All times are measured for real - nothing is typed in by hand.
"""

import csv
import os
import random
import time

import matplotlib
matplotlib.use("Agg")  # lets us save the graph without opening a window
import matplotlib.pyplot as plt

from main import lis_dp, lis_binary_search

INPUT_SIZES = [100, 500, 1000, 2000, 3000, 5000]
REPEATS = 3          # run each test 3 times and take the average
RESULTS_FOLDER = "results"


def measure_time(algorithm, data):
    """Average running time in milliseconds over REPEATS runs."""
    total = 0.0
    for _ in range(REPEATS):
        start = time.perf_counter()
        algorithm(data)
        end = time.perf_counter()
        total += (end - start)
    return (total / REPEATS) * 1000


def main():
    random.seed(42)  # same random data each run, so results are repeatable
    os.makedirs(RESULTS_FOLDER, exist_ok=True)

    rows = []
    print("Size    DP (ms)      Binary (ms)   Speedup   Lengths equal?")
    print("-" * 62)

    for size in INPUT_SIZES:
        # ONE list used for BOTH algorithms (identical input)
        data = [random.randint(-1000, 1000) for _ in range(size)]

        dp_time = measure_time(lis_dp, data)
        bs_time = measure_time(lis_binary_search, data)

        dp_length, _ = lis_dp(data)
        bs_length, _ = lis_binary_search(data)
        equal = (dp_length == bs_length)

        speedup = dp_time / bs_time
        rows.append([size, round(dp_time, 3), round(bs_time, 3),
                    round(speedup, 1), dp_length, bs_length, equal])

        print(f"{size:<7} {dp_time:<12.3f} {bs_time:<13.3f} {speedup:<9.1f} {equal}")

    # Save CSV
    csv_path = os.path.join(RESULTS_FOLDER, "benchmark_results.csv")
    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["n", "dp_time_ms", "binary_search_time_ms",
                        "speedup", "dp_lis_length", "binary_lis_length", "lengths_equal"])
        writer.writerows(rows)

    # Save graph
    sizes = [row[0] for row in rows]
    dp_times = [row[1] for row in rows]
    bs_times = [row[2] for row in rows]

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, dp_times, marker="o", label="Basic DP  O(n^2)")
    plt.plot(sizes, bs_times, marker="s", label="Tails + Binary Search  O(n log n)")
    plt.xlabel("Input size (n)")
    plt.ylabel("Average time (ms)")
    plt.title("LIS Performance Comparison")
    plt.legend()
    plt.grid(True)
    graph_path = os.path.join(RESULTS_FOLDER, "performance_graph.png")
    plt.savefig(graph_path, dpi=150, bbox_inches="tight")
    plt.close()

    print("\nSaved:", csv_path)
    print("Saved:", graph_path)


if __name__ == "__main__":
    main()
