# 📈 Longest Increasing Trend in Sales

**DSA-II Case Study No. 43 | Python | Dynamic Programming & Binary Search**

A Python implementation of the **Longest Increasing Subsequence (LIS)** problem using two approaches: Dynamic Programming and Tails Array with Binary Search. The project includes subsequence reconstruction, correctness testing, execution-time benchmarking, and performance analysis.

---

## 📖 Project Overview

The **Longest Increasing Trend in Sales** case study is based on the Longest Increasing Subsequence (LIS) problem.

Given a sequence of daily sales figures, the objective is to find the longest subsequence that is strictly increasing while preserving the original relative order of its elements. The selected elements do not need to be consecutive.

The project implements two algorithms, validates their correctness using test cases, and compares their execution performance on identical input data.

## 🎯 Problem Statement

An analyst wants to find the longest strictly increasing subsequence of daily sales figures, not necessarily consecutive days.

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

The selected values are strictly increasing and preserve their original order.

## 🎯 Objectives

- Understand the Longest Increasing Subsequence problem.
- Implement Dynamic Programming and Binary Search approaches.
- Reconstruct one valid longest increasing subsequence.
- Validate both algorithms using boundary and edge-case inputs.
- Compare execution times through benchmarking.
- Analyse time and auxiliary space complexity.
- Evaluate algorithm performance using graphs and measured results.

## ⚙️ Algorithms Implemented

### 1. Basic Dynamic Programming — O(n²)

The Dynamic Programming approach calculates the length of the longest increasing subsequence ending at each index. It checks previous elements and extends the best subsequence whenever a smaller value is found.

A parent array stores predecessor indices to reconstruct one valid subsequence.

| Complexity | Value |
|---|---:|
| Time | `O(n²)` |
| Auxiliary Space | `O(n)` |

### 2. Tails Array with Binary Search — O(n log n)

This approach maintains a `tails` array, where each position stores the smallest possible ending value for an increasing subsequence of a particular length.

Python's `bisect_left` function identifies the position where the current value should be inserted or replaced. The `tails_index` and `parent` arrays support reconstruction of an actual LIS.

| Complexity | Value |
|---|---:|
| Time | `O(n log n)` |
| Auxiliary Space | `O(n)` |

## 📂 Project Structure

```text
longest-increasing-trend-in-sales/
│
├── README.md
├── requirements.txt
├── main.py
├── test_cases.py
├── benchmark.py
│
├── docs/
│   ├── Algorithm_Design_Document_Final.pdf
│   ├── Benchmark_Analysis_Package.pdf
│   ├── Final_Analytical_Report.pdf
│   └── LIS_Sales_Trend_Presentation.pdf
│
├── screenshots/
│   ├── Main_Program_Output.png
│   ├── Test_Cases_Output.png
│   └── Benchmark_Execution_Output.png
│
└── results/
    ├── benchmark_results.csv
    ├── performance_graph.png
    └── performance_graph_logarithmic.png
```

**File Descriptions**

| File / Folder | Description |
|---|---|
| `main.py` | Implements both algorithms, reconstruction, and validation helpers. |
| `test_cases.py` | Runs 12 test cases against both algorithms. |
| `benchmark.py` | Measures execution times and generates benchmark outputs. |
| `requirements.txt` | Lists the external Python dependency. |
| `docs/` | Contains the final project documents and presentation. |
| `screenshots/` | Stores terminal execution screenshots. |
| `results/` | Stores automatically generated benchmark outputs. |

**Note:** The `results/` folder and its three output files are generated automatically when `benchmark.py` is executed. The `docs/` and `screenshots/` folders contain manually maintained project deliverables.

## 💻 Technologies Used

| Technology / Tool | Purpose |
|---|---|
| Python 3 | Implementation language. |
| Visual Studio Code | Development environment. |
| `bisect` | Binary Search using `bisect_left`. |
| Matplotlib | Performance graph generation. |
| CSV | Benchmark data storage. |

The modules `bisect`, `csv`, `os`, `random`, and `time` are part of Python's standard library.

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x
- Visual Studio Code or another Python development environment.

### 1. Clone the Repository

```bash
git clone https://github.com/sanikakangane/longest-increasing-trend-in-sales.git
cd longest-increasing-trend-in-sales
```

### 2. Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
matplotlib
```

## ▶️ Execution

Run all commands from the project root.

### Run the Main Program

```bash
python3 main.py
```

Executes both algorithms and displays their LIS lengths, reconstructed subsequences, and validation results.

### Run the Test Cases

```bash
python3 test_cases.py
```

Executes all 12 test cases and displays their PASS or FAIL status.

### Run the Benchmark

```bash
python3 benchmark.py
```

Runs both algorithms on identical generated inputs, measures their average execution times, and automatically creates the following files inside `results/`:

- `benchmark_results.csv`
- `performance_graph.png`
- `performance_graph_logarithmic.png`

Running the benchmark again overwrites the previously generated results.

## 🧪 Testing and Validation

The project contains **12 test cases** covering the following scenarios:

| Test Scenario | Description |
|---|---|
| Empty list | No input elements. |
| Single element | One-element sequence. |
| Already sorted | Strictly increasing values. |
| Reverse sorted | Strictly decreasing values. |
| All duplicates | All values are identical. |
| Duplicate-heavy | Multiple repeated values. |
| Negative values | Sequence containing negative numbers. |
| Mixed signs | Negative and positive values. |
| Classic LIS example | Standard LIS problem example. |
| Two elements increasing | Two increasing values. |
| Two elements decreasing | Two decreasing values. |
| Zig-zag sales | Alternating increases and decreases. |

Each algorithm is checked for:

- Correct expected LIS length.
- Correct reconstructed subsequence length.
- Strictly increasing order.
- Preservation of original input order.

**Recorded test run: 12 out of 12 test cases passed.**

**Testing limitation:** The automated test suite contains valid numeric inputs only. Invalid-input behaviour is not included in these 12 tests.

### Execution Screenshots

- [Main Program Output](screenshots/Main_Program_Output.png)
- [Test Cases Output](screenshots/Test_Cases_Output.png)
- [Benchmark Execution Output](screenshots/Benchmark_Execution_Output.png)

## 📊 Performance Analysis

The benchmark compares both algorithms using the same randomly generated input for each input size.

**Benchmark methodology:**
- Input sizes: 100, 500, 1,000, 2,000, 3,000 and 5,000.
- Random seed: 42.
- Repetitions: 3 per algorithm and input size.
- Measurement: Average execution time using `time.perf_counter()`.

### Latest Recorded Benchmark

| Metric | Dynamic Programming | Tails + Binary Search |
|---|---:|---:|
| Execution time at n = 5,000 | 520.405 ms | 0.766 ms |
| Time complexity | `O(n²)` | `O(n log n)` |
| Auxiliary space | `O(n)` | `O(n)` |

The measured speedup at this input size is **679.2×**.

### Performance Graphs

**Linear Scale**

![Linear Performance Graph](results/performance_graph.png)

**Logarithmic Scale**

![Logarithmic Performance Graph](results/performance_graph_logarithmic.png)

### Benchmark Data

[View Complete Benchmark Results (CSV)](results/benchmark_results.csv)

**Note:** Execution times may vary depending on hardware, Python environment, and system load. The theoretical time complexities remain unchanged.

## ✅ Results and Observations

- Both algorithms correctly calculate the LIS length and reconstruct a valid subsequence for the tested inputs.
- All 12 automated test cases passed.
- Both algorithms produced matching LIS lengths across the benchmark inputs.
- The performance difference becomes more significant as input size increases.
- Tails Array with Binary Search is more suitable for larger sequences because of its `O(n log n)` time complexity.

## 📝 Conclusion

This case study implements and compares two solutions to the Longest Increasing Subsequence problem.

The Basic Dynamic Programming approach provides a straightforward solution with `O(n²)` time complexity, while the Tails Array with Binary Search approach improves performance to `O(n log n)`.

Both algorithms use `O(n)` auxiliary space and reconstruct one valid increasing subsequence.

The testing and benchmarking results demonstrate the practical advantage of the optimized Binary Search approach for larger inputs, while Dynamic Programming remains a useful baseline for understanding and verifying the problem.

## 📚 References

1. [Python Official Documentation](https://docs.python.org/3/)
2. [Python `bisect` Module](https://docs.python.org/3/library/bisect.html)
3. [Matplotlib Documentation](https://matplotlib.org/stable/)
4. ITM Skills University – DSA-II Case Study No. 43.

---

## 👩‍💻 Developer

**Sanika Kangane**

B.Tech – Computer Science and Engineering  
ITM Skills University

| Detail | Information |
|---|---|
| Subject | Data Structures and Algorithms – II |
| Case Study | Longest Increasing Trend in Sales |
| Programming Language | Python |
| Development Environment | Visual Studio Code |

---

<p align="center">
  <strong>Developed as part of the DSA-II academic case study.</strong>
</p>