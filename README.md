<<<<<<< HEAD
# 📈 Longest Increasing Trend in Sales

**DSA-II Case Study | Python | Algorithm Design and Performance Analysis**

A Python implementation of the **Longest Increasing Subsequence (LIS)** problem using two approaches: Dynamic Programming and Tails Array with Binary Search. The project includes subsequence reconstruction, correctness testing, execution-time benchmarking, and a performance graph.

---

## 📖 Project Overview

The **Longest Increasing Trend in Sales** case study is based on the Longest Increasing Subsequence (LIS) problem.

Given a sequence of sales values, the objective is to find the longest subsequence that is strictly increasing while preserving the original relative order of its elements. The selected elements do not need to be consecutive.

This project implements two algorithms, verifies their results using test cases, and compares their performance on identical input data.

## 🎯 Problem Statement

Given an array of sales values, find:

1. The length of the longest strictly increasing subsequence.
2. One valid longest increasing subsequence.

**Example**

Input:

```python
[10, 20, 15, 30, 25, 40]
```

Output:

```text
Length of LIS: 4
Longest Increasing Subsequence: [10, 20, 30, 40]
```

The subsequence `[10, 20, 30, 40]` is strictly increasing, preserves the original order, and contains four elements.

## 🎯 Objectives

- Understand the Longest Increasing Subsequence problem.
- Implement the Dynamic Programming approach.
- Implement the Tails Array with Binary Search approach.
- Reconstruct one valid longest increasing subsequence.
- Validate both algorithms using normal and edge-case inputs.
- Measure and compare their execution times.
- Analyse time and auxiliary space complexity.
- Present the benchmark comparison using a graph and CSV file.

## ⚙️ Algorithms Implemented

### 1. Basic Dynamic Programming — O(n²)

The Dynamic Programming approach calculates the length of the longest increasing subsequence ending at each index. For each element, it checks the preceding elements and updates the best length when a smaller value can extend the subsequence.

The implementation also stores parent indices to reconstruct one valid subsequence.

| Complexity | Value |
|---|---:|
| Time | `O(n²)` |
| Auxiliary Space | `O(n)` |

### 2. Tails Array with Binary Search — O(n log n)

This approach maintains a `tails` array. Each position represents the smallest possible ending value for an increasing subsequence of a particular length.

The Python `bisect_left` function finds the position where the current value should be inserted or replaced. This ensures that equal values are not counted as an increase. Parent indices are also maintained to reconstruct one valid longest increasing subsequence.

| Complexity | Value |
|---|---:|
| Time | `O(n log n)` |
| Auxiliary Space | `O(n)` |

## 📂 Project Structure

```text
DSA-2-CASE-STUDY/
│
└── Longest-Increasing-Trend-in-Sales/
    │
    ├── README.md
    ├── requirements.txt
    ├── main.py
    ├── test_cases.py
    ├── benchmark.py
    │
    └── results/
        ├── benchmark_results.csv
        └── performance_graph.png
```

### File Descriptions

| File / Folder | Description |
|---|---|
| `README.md` | Project overview, methodology, results, and instructions. |
| `requirements.txt` | Lists the external Python dependency. |
| `main.py` | Implements both LIS algorithms, input validation, and subsequence validation. |
| `test_cases.py` | Runs 12 test cases against both algorithms. |
| `benchmark.py` | Measures execution times and generates the CSV file and graph. |
| `results/` | Stores generated benchmark outputs. |
| `benchmark_results.csv` | Contains the measured benchmark results. |
| `performance_graph.png` | Visual comparison of the algorithms' execution times. |

## 💻 Technologies Used

| Technology / Tool | Purpose |
|---|---|
| Python 3 | Implementation language. |
| Visual Studio Code | Development environment. |
| `bisect` | Binary Search support through `bisect_left`. |
| Matplotlib | Performance graph generation. |
| CSV | Storage of benchmark measurements. |

The Python modules `bisect`, `csv`, `os`, `random`, and `time` are part of the Python standard library.

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x
- Visual Studio Code (or another Python development environment)

### 1. Get the Project

Clone the GitHub repository:

```bash
git clone <your-repository-url>
```

Open the cloned `Longest-Increasing-Trend-in-Sales` folder in Visual Studio Code.

### 2. Install the Dependency

Run this command from the project root, where `requirements.txt` is located:

```bash
python3 -m pip install -r requirements.txt
```

The `requirements.txt` file should contain:

```text
matplotlib
```

## ▶️ Execution

Run each command from the `Longest-Increasing-Trend-in-Sales` project root.

### Run the Main Program

```bash
python3 main.py
```

Runs both LIS algorithms on the example input and displays their lengths, reconstructed subsequences, and validation results.

### Run the Test Cases

```bash
python3 test_cases.py
```

Runs all 12 test cases against both algorithms and reports whether each result passes validation.

### Run the Benchmark

```bash
python3 benchmark.py
```

Runs both algorithms on the same generated input for each input size, measures their average execution times, and saves the benchmark CSV and graph in the `results/` folder.

## 🧪 Testing and Validation

The test suite contains **12 test cases** covering the following inputs and patterns:

| Test Scenario | Example / Description |
|---|---|
| Empty list | No input elements. |
| Single element | A sequence containing one value. |
| Already sorted | Values are strictly increasing. |
| Reverse sorted | Values are strictly decreasing. |
| All duplicates | Every value is the same. |
| Duplicate-heavy input | Several repeated values. |
| Negative values | A sequence containing negative numbers. |
| Mixed negative and positive values | Both negative and positive numbers. |
| Classic LIS example | A standard mixed sequence. |
| Two elements increasing | Two values in increasing order. |
| Two elements decreasing | Two values in decreasing order. |
| Zig-zag sales | Alternating increases and decreases. |

Each algorithm is checked for the expected LIS length, the reconstructed subsequence's length, and whether the returned sequence is strictly increasing and appears in the original input in the correct order.

**Recorded test run: 12 of 12 tests passed.**

## 📊 Performance Analysis

The benchmark compares both algorithms using the same randomly generated input for each input size. The benchmark code uses a fixed random seed for repeatable input data and runs each algorithm three times per size, reporting the average execution time.

### Recorded Benchmark Results

The following values are taken from the project's `results/benchmark_results.csv` file.

| Input Size (n) | Dynamic Programming (ms) | Tails + Binary Search (ms) | Speedup | LIS Lengths Equal? |
|---:|---:|---:|---:|:---:|
| 100 | 0.168 | 0.016 | 10.5× | Yes |
| 500 | 4.585 | 0.084 | 54.6× | Yes |
| 1,000 | 19.790 | 0.182 | 108.5× | Yes |
| 2,000 | 83.533 | 0.359 | 232.7× | Yes |
| 3,000 | 217.723 | 0.610 | 357.2× | Yes |
| 5,000 | 494.943 | 0.863 | 573.5× | Yes |

**Observation:** In this recorded benchmark, the Tails Array with Binary Search approach was approximately **573.5× faster** than Basic Dynamic Programming for an input size of 5,000. Both algorithms returned the same LIS length for every benchmark input.

### Performance Graph

The graph below is generated by `benchmark.py` from the measured execution times.

![LIS Performance Comparison](results/performance_graph.png)

### Benchmark Data

[View the complete benchmark results (CSV)](results/benchmark_results.csv)

**Note:** Execution times are measurements from one recorded run and may vary depending on the computer, Python environment, and system load. The theoretical time complexities remain `O(n²)` for Dynamic Programming and `O(n log n)` for Tails Array with Binary Search.

## ✅ Results and Observations

- Both algorithms successfully calculate the LIS length and reconstruct a valid subsequence for the tested inputs.
- All 12 test cases passed in the recorded test run.
- Both algorithms returned equal LIS lengths for all six benchmark input sizes.
- The measured performance difference increased as the input size grew.
- The benchmark results illustrate the practical advantage of the `O(n log n)` approach for larger inputs.

## 📝 Conclusion

This case study implements and compares two solutions to the Longest Increasing Subsequence problem.

The Basic Dynamic Programming approach provides a direct solution with `O(n²)` time complexity. The Tails Array with Binary Search approach reduces the time complexity to `O(n log n)` while maintaining `O(n)` auxiliary space.

The test cases validate the correctness of both implementations, while the benchmark and performance graph demonstrate the difference in execution time as the input size increases. The project highlights the importance of selecting an appropriate algorithm based on its time and space complexity.

## 📚 References

1. [Python Official Documentation](https://docs.python.org/3/)
2. [Python `bisect` Module](https://docs.python.org/3/library/bisect.html)
3. [Matplotlib Documentation](https://matplotlib.org/stable/)
4. Data Structures and Algorithms — Longest Increasing Subsequence.

---

## 👩‍💻 Developer

**Sanika Kangane**  
B.Tech — Computer Science and Engineering, Second Year  
ITM Skills University

| Detail | Information |
|---|---|
| Subject | Data Structures and Algorithms — II |
| Case Study | Longest Increasing Trend in Sales |
| Programming Language | Python |
| Development Environment | Visual Studio Code |

---

<p align="center">
  <strong>Developed as part of the DSA-II academic case study.</strong>
</p>
=======

>>>>>>> 3aa76e927416ebba791080e21b18efd547311f87
