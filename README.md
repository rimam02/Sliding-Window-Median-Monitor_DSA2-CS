
# Sliding-Window Median Monitor

### DSA-II | Case Study 82
**Heaps, Deques and Lazy Deletion**

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![DSA](https://img.shields.io/badge/Domain-Data%20Structures%20%26%20Algorithms-orange)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## Project Overview

The Sliding-Window Median Monitor is a Python-based project designed to calculate the median of a continuously moving window of fixed size.

The project implements and compares three algorithmic approaches to evaluate their correctness, execution time, memory efficiency and scalability.

Instead of repeatedly sorting every window, optimized heap-based approaches maintain the median dynamically using two heaps, a deque, unique indices and lazy deletion.

## Problem Statement

Given an array of numerical readings and a fixed window size `w`, calculate the median of every consecutive window while efficiently handling the insertion of new elements and expiration of old elements.

The system must correctly handle duplicate values, negative numbers, odd and even window sizes, and invalid inputs.

## Objectives

- Calculate accurate sliding-window medians.
- Implement and compare multiple algorithmic approaches.
- Efficiently manage expired elements using lazy deletion.
- Handle duplicate values using unique indices.
- Control heap memory growth through periodic cleanup.
- Validate correctness using automated test cases.
- Analyze performance across different input and window sizes.

---

## Key Features

- Interactive command-line interface
- Custom numerical input
- Odd and even window size support
- Duplicate and negative value handling
- Input validation and error handling
- Two-heap median calculation
- Lazy deletion of expired elements
- Memory-efficient bounded heaps
- Automated correctness testing
- Runtime benchmarking
- CSV performance reports
- Graphical performance visualization

---

## Algorithms Implemented

### 1. Per-Window Sorting

The baseline approach extracts each window, sorts its elements and calculates the median using the middle element or the average of the two middle elements.

This approach is simple and reliable but becomes computationally expensive for larger windows.

### 2. Two Heaps with Lazy Deletion

This approach maintains two heaps:

- Max Heap: Stores the smaller half of the active readings.
- Min Heap: Stores the larger half of the active readings.

A deque tracks the order of incoming readings, while a dictionary tracks active indices and heap membership.

Expired elements are logically removed immediately and physically removed when they reach a heap root.

### 3. Bounded Heaps with Periodic Cleanup

This optimized approach extends lazy deletion by periodically removing expired heap entries.

When the combined physical heap size exceeds twice the window size, both heaps are rebuilt using only active elements.

This prevents excessive memory growth and improves scalability.

---

## Algorithm Complexity Analysis

| Approach | Time Complexity | Auxiliary Space |
|----------|-----------------|-----------------|
| Per-Window Sorting | O(nw log w) | O(w) |
| Lazy Heaps | O(n log n) | O(n) |
| Bounded Heaps | O(n log w) amortized | O(w) |

Where:

- `n` = Total number of readings
- `w` = Sliding-window size

These simplified upper bounds assume w >= 2 and exclude input and output storage.

Bounded heaps provide better memory efficiency by restricting the accumulation of expired entries.

---

## Data Structures Used

| Data Structure | Purpose |
|----------------|---------|
| Python List | Stores readings and median results |
| Max Heap | Maintains the smaller half of readings |
| Min Heap | Maintains the larger half of readings |
| Deque | Tracks and expires the oldest reading |
| Dictionary | Tracks active indices and heap membership |
| Tuple | Stores values with unique indices |

---

## System Workflow

```mermaid
flowchart TD
    A[Start] --> B[Display Main Menu]
    B --> C[Select Operation]
    C --> D[Demo or Custom Input]
    C --> E[Automated Testing]
    C --> F[Benchmarking]
    C --> G[Exit]

    D --> H[Validate Input]
    H --> I[Per-Window Sorting]
    H --> J[Lazy Heaps]
    H --> K[Bounded Heaps]

    I --> L[Compare Median Results]
    J --> L
    K --> L

    L --> M[Display Output]
    E --> N[Display Test Results]
    F --> O[Generate CSV and Graph]

    M --> B
    N --> B
    O --> B
```

---

## Median Calculation

For an odd window size:

```
Median = Middle element
```

For an even window size:

```
Median = (First middle element + Second middle element) / 2
```

Using two balanced heaps:

```
Odd window:
Median = Maximum of lower half

Even window:
Median = (Maximum of lower half + Minimum of upper half) / 2
```

The total number of complete sliding windows is:

```
Number of windows = n - w + 1
```

---

## Sample Input and Output

### Input

```text
Readings: [1, 3, 5, 2, 8, 7, 4]
Window Size: 3
```

### Sliding-Window Calculation

| Window | Sorted Window | Median |
|--------|---------------|--------|
| [1, 3, 5] | [1, 3, 5] | 3 |
| [3, 5, 2] | [2, 3, 5] | 3 |
| [5, 2, 8] | [2, 5, 8] | 5 |
| [2, 8, 7] | [2, 7, 8] | 7 |
| [8, 7, 4] | [4, 7, 8] | 7 |

### Output

```text
Sorting:       [3, 3, 5, 7, 7]
Lazy heaps:    [3, 3, 5, 7, 7]
Bounded heaps: [3, 3, 5, 7, 7]

All match: True
```

All three approaches produce identical median results.

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3 | Core programming language |
| heapq | Heap operations |
| collections.deque | Sliding-window management |
| unittest | Automated testing |
| random | Test dataset generation |
| time | Runtime measurement |
| statistics | Median runtime calculation |
| csv | Benchmark report generation |
| Matplotlib | Performance visualization |
| VS Code | Development environment |
| Git and GitHub | Version control and project hosting |

---

## Project Structure

```text
Sliding-Window-Median-Monitor_DSA2-CS/
│
├── main.py
├── median.py
├── benchmark.py
├── test_cases.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── results/
│   ├── benchmark.csv
│   ├── runtime.png
│   └── environment.txt
│
├── Algorithm_Design_Document.docx
├── Analytical_Report.docx
├── Presentation.pptx
└── Sliding_Window_Animation.mp4
```

### File Description

| File | Description |
|------|-------------|
| main.py | Main menu and program execution |
| median.py | Median algorithms and supporting functions |
| benchmark.py | Performance measurement and visualization |
| test_cases.py | Automated correctness testing |
| requirements.txt | External Python dependencies |
| benchmark.csv | Recorded benchmark results |
| runtime.png | Runtime comparison graph |
| environment.txt | Benchmark environment details |

---

## Installation and Setup

### Prerequisites

- Python 3
- pip
- Git (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/rimam02/Sliding-Window-Median-Monitor_DSA2-CS.git
```

### Step 2: Open the Project Directory

```bash
cd Sliding-Window-Median-Monitor_DSA2-CS
```

### Step 3: Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

### Step 4: Run the Project

```bash
python3 main.py
```

---

## Application Menu

```text
SLIDING-WINDOW MEDIAN MONITOR

1. Demo
2. Custom readings
3. Run tests
4. Benchmark
5. Exit

Choice:
```

| Option | Function |
|--------|----------|
| 1 | Execute predefined demonstration |
| 2 | Enter custom readings and window size |
| 3 | Execute automated test cases |
| 4 | Run performance benchmarking |
| 5 | Exit the application |

---

## Testing and Validation

The project uses Python's unittest framework to verify algorithm correctness.

### Test Scenarios

| Test Scenario | Expected Behavior |
|---------------|-------------------|
| Odd window size | Return middle element |
| Even window size | Return average of middle elements |
| Duplicate values | Correctly distinguish and expire readings |
| Negative values | Calculate correct median |
| Window size = 1 | Return original readings |
| Window size = array length | Return a single median |
| Invalid window size | Raise validation error |
| Increasing sequence | Maintain correct medians |
| Decreasing sequence | Maintain correct medians |
| Random inputs | Produce consistent results |
| Adversarial inputs | Maintain algorithm correctness |

### Run Automated Tests

```bash
python3 test_cases.py
```

The automated test suite contains four test groups:

- Example-based testing
- Invalid input testing
- Randomized testing
- Adversarial testing

The recorded project test run passed all four groups.

---

## Performance Benchmarking

The benchmarking module evaluates all three algorithms across different dataset sizes, window sizes and input distributions.

### Benchmark Configuration

| Parameter | Values |
|-----------|--------|
| Input sizes | 1,000, 5,000, 20,000 |
| Window sizes | 10, 100, 500 |
| Distributions | Random, Increasing, Duplicates |
| Algorithms | Sorting, Lazy Heaps, Bounded Heaps |
| Repetitions | 3 per configuration |
| Random seed | 82 |
| Total benchmark records | 81 |
| Total timed executions | 243 |

Median execution time is recorded to reduce the influence of runtime fluctuations.

### Recorded Benchmark Results

Random readings with a window size of 500:

| Input Size | Sorting (ms) | Lazy Heaps (ms) | Bounded Heaps (ms) |
|------------|-------------:|----------------:|-------------------:|
| 1,000 | 9.9305 | 0.9315 | 0.9632 |
| 5,000 | 85.6469 | 6.5413 | 6.7880 |
| 20,000 | 381.2902 | 29.0211 | 28.7501 |

For 20,000 random readings with a window size of 500, bounded heaps achieved approximately 13.26x speedup compared with per-window sorting.

Actual execution times may vary depending on hardware, operating system and Python version.

### Runtime Comparison Graph

![Runtime Comparison](results/runtime.png)

### Run Benchmark

```bash
python3 benchmark.py
```

Generated files:

- [Benchmark Results CSV](results/benchmark.csv)
- [Runtime Comparison Graph](results/runtime.png)
- [Benchmark Environment](results/environment.txt)

---

## Real-World Applications

Sliding-window median algorithms can be applied to:

- Temperature and environmental monitoring
- Network latency monitoring
- Financial data analysis
- Sensor data processing
- Traffic monitoring
- Industrial equipment monitoring
- Noise reduction in numerical data streams

The median is particularly useful because it is less sensitive to extreme values and outliers than the arithmetic mean.

These are potential applications of the algorithm; the current project operates on numerical inputs through a command-line interface.

---

## Project Documentation

| Deliverable | Link |
|-------------|------|
| Algorithm Design Document | [View Document](Algorithm_Design_Document.docx) |
| Analytical Report | [View Report](Analytical_Report.docx) |
| Project Presentation | [View Presentation](Presentation.pptx) |
| Project Animation | [View Demonstration](Sliding_Window_Animation.mp4) |
| Benchmark Results | [View CSV](results/benchmark.csv) |
| Runtime Graph | [View Graph](results/runtime.png) |

---

## Limitations

- The current implementation uses a command-line interface.
- The window size remains fixed during each execution.
- Performance depends on input distribution and window size.
- Lazy heaps may accumulate expired entries.
- Periodic cleanup introduces occasional additional processing.
- The current implementation does not connect to live external data streams.

---

## Future Enhancements

- Develop a graphical or web-based dashboard.
- Integrate real-time sensor data streams.
- Support dynamically changing window sizes.
- Add interactive performance visualizations.
- Compare additional median-maintenance algorithms.
- Extend the system to support larger streaming datasets.

---

## Conclusion

The Sliding-Window Median Monitor demonstrates how appropriate data structures and algorithmic optimization can improve computational efficiency.

While per-window sorting provides a straightforward baseline, two heaps with lazy deletion reduce repeated sorting operations. Bounded heaps further improve memory efficiency through periodic cleanup.

The project combines algorithm design, correctness testing, complexity analysis and empirical benchmarking to demonstrate practical applications of Data Structures and Algorithms.

---

## Developer

**Rima Maji**

**Programme:** B.Tech Computer Science and Engineering

**Subject:** Data Structures and Algorithms II

**Case Study:** 82 - Sliding-Window Median Monitor

---

Developed as an academic project to demonstrate efficient algorithm design, testing and performance analysis.
