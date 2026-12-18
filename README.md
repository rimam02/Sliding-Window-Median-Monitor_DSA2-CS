# Case Study 82: Sliding-Window Median Monitor

Run `python3 main.py` in this folder. For graphs install `python3 -m pip install -r requirements.txt`. No external dependencies are needed for the algorithms or tests. Run `python3 test_cases.py` and `python3 benchmark.py` independently if desired.

Input: finite sequence of integers, window size 1 <= w <= n. Empty input and invalid windows are rejected. Output: n-w+1 medians, in arrival order; even windows use the arithmetic mean of the middle pair. Very large integers may lose precision in floating-point even medians. Output is retained in memory.

## Algorithm design
Sorting pseudocode: for each complete window, sort its values and return the middle value or average of the middle pair. Sorting preserves the multiset, so the median is correct. Worst-case time O((n-w+1) w log(w+1)), auxiliary space O(w), excluding input/output.

Heap pseudocode: expire oldest index from deque and active membership map; decrement its logical heap size; prune invalid roots and rebalance; insert new indexed reading into appropriate half; rebalance; optionally rebuild heaps when physical entries exceed 2w; emit median once window is full.

Invariant: active indices belong to exactly one logical heap; lower half values are no larger than upper half values; lower half has equal size or one extra; roots are valid after pruning. Insertion preserves ordering and moving a boundary root preserves ordering while restoring balance. Expiration cannot violate ordering and removes exactly the intended occurrence. Thus the roots identify the middle rank(s). The deque tracks FIFO expiry; dictionary membership implements lazy deletion without a separate tombstone set. Unique indices distinguish duplicates. Arbitrary heap deletion otherwise requires locating an entry (linear search in a standard heap).

Unbounded lazy heaps: O(n log(n+1)) total worst-case upper bound, O(n) auxiliary space. Bounded heaps: O(n log(w+1)) amortized total time, O(w) auxiliary space. Rebuilding costs O(w) and requires at least order-w insertions since the previous rebuild. Individual updates may be slower due to pruning/rebuilding. All approaches retain O(n-w+1) output space separately.

## Experiments
Fixed seed 82; same datasets for all methods; three runs per configuration; median elapsed time; correctness checked outside timed region. Peak heap entries are measured separately, not actual bytes. Results depend on machine, interpreter and data order. Python sorting is adaptive and can be particularly fast on ordered data or small windows. See results/benchmark.csv and runtime.png. The included results were generated in the build environment; rerun locally for your own evidence.

## Submission status
This is the runnable source and benchmark package, with design notes. The formal 5–7 page analytical report and four-slide presentation are separate deliverables, not included here.
