<!-- node-id: 1.1.2; role: section -->
# Make repeated numerical work measurable
<!-- learning-navigation: start 1.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 4 of 17 in this chapter**
> 📍 Course step 12 of 579 · Current lesson 1.1.2
>
> **[Next → 1.1.3 Diagnose and recover from file, import and type errors](03-trace-debug-test.md#trace-debug-and-test-a-python-program)**
>
> [← Previous · 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1-2)

<!-- learning-navigation: end 1.1.2 top -->

Can you double every count without writing a Python loop? Finish language fundamentals and [the NumPy grid lesson](../02-core-scientific-libraries/01-numpy.md) first. A numerical array stores values with a declared representation, called its dtype.

Four vans carry 1, 2, 3 and 4 parcels. Doubling each gives 2, 4, 6 and 8. Their sum is 20. Vectorization asks a numerical library to apply the operation across its stored array. A float32 number occupies four bytes and float64 occupies eight. The expression one hundred million plus one needs more precision than float32 can retain at that magnitude.

![Original parcels     1   2   3   4. Doubled parcels      2   4   6   8. Sum                  20 parcels. 4 float32 values     16 bytes](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/1.1.2.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.1.2.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/1.1.2.py
```

```python
import cProfile
import numpy as np
from joblib import Parallel, delayed

def double(value):
    return value * 2

def main():
    counts = np.array([1, 2, 3, 4], dtype=np.float32)
    doubled = counts * 2
    print(doubled.astype(int).tolist())
    print(int(doubled.sum()), counts.nbytes)
    low = np.float32(100_000_000) + np.float32(1)
    high = np.float64(100_000_000) + np.float64(1)
    print(int(low), int(high))
    print(counts.flags.c_contiguous)
    profiler = cProfile.Profile()
    profiler.runcall(double, 4)
    print("profile captured", len(profiler.getstats()) > 0)
    print(Parallel(n_jobs=2, prefer="threads")(delayed(double)(x) for x in [1, 2, 3, 4]))

if __name__ == "__main__":
    main()
```

Expected output

```text
[2, 4, 6, 8]
20 16
100000000 100000001
True
profile captured True
[2, 4, 6, 8]
```

`astype` converts the displayed values to integers. `nbytes` counts the array buffer. Contiguous means neighboring elements are stored together in this row. cProfile records calls and time by function. Run `python -m cProfile -s cumulative` followed by the script path to see its report. For line timing, open the example and add `from line_profiler import LineProfiler`. Replace the cProfile construction by `profiler = LineProfiler(double)`, call `profiler.runcall(double, 4)`, and use `profiler.print_stats()` to inspect calls by source line. See the [verified profiler example](examples/line_profile.py). Timing depends on the machine. Use repeated timeit measurements for a speed comparison. Thread workers can overlap waiting or compiled work that releases Python's interpreter lock. For CPU Python code, use joblib's process backend or multiprocessing with a main guard. Processes have separate memory and startup overhead. A shorter tiny job may become slower after parallelization. Compare measured time, memory and identical results before choosing.

<a id="quiz-1-1-2"></a>

## Practical quiz

> [!TIP]
> Replace the four counts with [2, 4, 6]. Predict the doubled sum and float32 buffer size, run, and explain why switching to float64 changes the byte count. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.1.2.md) · [Fresh retry](practice/1.1.2.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 4 of 17 in this chapter**
> 📍 Course step 12 of 579 · Current lesson 1.1.2
>
> **[Next → 1.1.3 Diagnose and recover from file, import and type errors](03-trace-debug-test.md#trace-debug-and-test-a-python-program)**
>
> [← Previous · 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1-2)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/1.1.2.png)

<!-- learning-navigation: end 1.1.2 bottom -->
