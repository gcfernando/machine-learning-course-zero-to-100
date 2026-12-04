<!-- node-id: 1.1.2; role: section -->
# Make repeated numerical work measurable

**By the end of this unit, you can predict the result of a numerical operation and name the work a timing comparison should include.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.1 Python for Machine Learning](README.md#python-for-machine-learning) → 1.1.2 Writing Efficient Numerical Code

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.1.2 · Writing Efficient Numerical Code.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.1 · Python for Machine Learning](README.md#python-for-machine-learning) introduces how to trace a running total through a list of call outcomes.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Make repeated numerical work measurable](#lesson-1-1-2-part-1) · [2. Work it out · Predict the result of a numerical operation and name the work a timing comparison should include](#lesson-1-1-2-part-2) · [3. From the saved model to the browser](#lesson-1-1-2-part-3) · [Practice and answers](#lesson-1-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 1.1.2 / Steps 1–3 · Make repeated numerical work measurable</strong></p>

<a id="lesson-1-1-2-step-1"></a>

## 1. Introduction: build intuition

Two people can count the same slips at different speeds. Would measuring one stopwatch tick tell you which method to use? You’ll compare a Python sum and an array sum while checking they answer the same question.

<a id="lesson-1-1-2-step-2"></a>

## 2. What it is and why it matters

Numerical efficiency concerns time and memory for a specified calculation. A vectorized operation asks a numerical library to work on a whole array. Converting a list to an array also costs time, so state whether conversion is part of the measurement.

<a id="lesson-1-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

For four outcomes use the clearest correct calculation. For many repeated calculations, time representative data and include conversion if the real workflow pays for it. Multiple workers can spend more time coordinating than computing on a tiny input.

<a id="lesson-1-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 1.1.2 / Steps 4–5 · Work it out · Predict the result of a numerical operation and name the work a timing comparison should include</strong></p>

<a id="lesson-1-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The values are just four small integer outcomes. Timing two methods on different rows, or timing only one method’s data conversion, would confound the comparison. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What if a new call contributes the outcome zero?

**Worked reasoning.** Its addition leaves the sum unchanged, although reading and storing another value still takes work.

First add 1 + 0 + 0 + 1 = 2. The script constructs an integer array once, checks that both implementations give 2, and times 1,000 reductions three times. It reports the smallest time for each on your machine, in seconds. Treat it as a warm-input measurement. Changing array size can change the ranking.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.1.2**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    values = np.array(targets, dtype=np.int64)
    assert sum(targets) == values.sum() == 2
    for name, operation in [("Python", lambda: sum(targets)), ("NumPy", values.sum)]:
        timings = repeat(operation, number=1000, repeat=3)
        print("1.1.2", name, "best seconds per 1000 sums:", min(timings))

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.1.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>[2, 4, 6, 8]</code> |

</details>

<a id="lesson-1-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 1.1.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

Changing the implementation of a sum need not change baseline probabilities. Verify agreement on the training counts before timing. A speed result for this four-value reduction cannot tell you the latency of model fitting or of a full HTTP request. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The browser does no training-time aggregation. An identical payload must produce the same probability after an optimization. Compare the unrounded API response for 1/email before measuring end-to-end response time. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** First add 1 + 0 + 0 + 1 = 2.

**Check your understanding.** Why compare the sums before comparing the times?

**Try it.** Work out the expected sum after appending a constructed zero outcome. State one cost you would include if the real input arrived as CSV for every call.

[Check the shared-project answers](../shared-project-answers.md#answer-1-1-2)

<a id="quiz-1-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can predict the result of a numerical operation and name the work a timing comparison should include** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.1.3 · Trace, Debug and Test a Python Program](03-trace-debug-test.md#trace-debug-and-test-a-python-program). There you will design one passing and one failing test for a call input.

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
