<!-- node-id: 1.3.4; role: section -->
# Estimate a computation before choosing hardware

**By the end of this unit, you can estimate the storage for a numerical input and state what that estimate leaves out.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.3 Supporting Tools](README.md#move-a-record-between-representations) → 1.3.4 Compute Environments

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3.4 · Compute Environments.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.3 · Supporting Tools](README.md#move-a-record-between-representations) introduces how to turn a raw row into a request that can be exchanged between programs.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Estimate a computation before choosing hardware](#lesson-1-3-4-part-1) · [2. Work it out · Estimate the storage for a numerical input and state what that estimate leaves out](#lesson-1-3-4-part-2) · [3. From the saved model to the browser](#lesson-1-3-4-part-3) · [Practice and answers](#lesson-1-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 16 of 17 in this chapter**
> 📍 Course step 24 of 579 · Current lesson 1.3.4
>
> **[Next → 1.3.5 Validate a local data exchange without changing identities](05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)**
>
> [← Previous · 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-4)

<!-- learning-navigation: end 1.3.4 top -->

</details>

<a id="lesson-1-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 1.3.4 / Steps 1–3 · Estimate a computation before choosing hardware</strong></p>

<a id="lesson-1-3-4-step-1"></a>

## 1. Introduction: build intuition

Before ordering a bigger machine, estimate how much room the numbers would need. You’ll calculate the size of the model’s small training matrix and identify what that estimate leaves out.

<a id="lesson-1-3-4-step-2"></a>

## 2. What it is and why it matters

A byte measures storage. A 64-bit floating-point number occupies eight bytes because eight bits make a byte. A dense matrix stores one value for every row and column, including zero values.

<a id="lesson-1-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Estimate storage and work before selecting a CPU or accelerator. The size of one input matrix answers a narrow question. A complete training process also needs memory for the program, intermediate arrays and solver state.

<a id="lesson-1-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 1.3.4 / Steps 4–5 · Work it out · Estimate the storage for a numerical input and state what that estimate leaves out</strong></p>

<a id="lesson-1-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

One raw call has a count and a channel. It becomes three numeric inputs after preprocessing: scaled count, email indicator and phone indicator. Counting the two raw columns would underestimate the size of the dense numerical training input. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose a row has three 64-bit numbers. Use this case to estimate the storage for a numerical input and state what that estimate leaves out.

**Worked reasoning.** How many bytes hold those values? Each uses eight bytes, so the values use 24 bytes before array metadata or temporary copies.

There are 96 training rows. Three values per row give 288 numbers. Eight bytes each gives 2,304 bytes. The program constructs an illustrative zero-filled array of the same shape and checks its `nbytes`. The zeros stand in for storage slots; they are not observed feature values.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3.4**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    matrix = np.zeros((96, 3), dtype=np.float64)
    print("1.3.4 dense training input bytes:", matrix.nbytes)

### Miniature worked example and further practice

Will a tiny parcel calculation need an accelerator? First compare the work and transfer sizes. A CPU runs general program instructions. GPUs execute many similar numerical operations in parallel. TPUs are accelerators designed for tensor operations.

Multiplying a 2 by 3 matrix by a 3 by 4 matrix produces a 2 by 4 result. Each output combines three products. That is 24 multiplications. A float32 result stores eight values using 32 bytes. A device also needs its inputs, intermediate results and runtime memory. Moving a small job can take longer than computing it locally.

![Input A shape     2 by 3. Input B shape     3 by 4. Output shape      2 by 4. Multiplications   2 * 3 * 4 = 24](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.4.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.3.4.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1.3.4.py
```

```python
import numpy as np

a = np.arange(6, dtype=np.float32).reshape(2, 3)
b = np.ones((3, 4), dtype=np.float32)
result = a @ b
print(result.tolist())
print(result.shape, result.nbytes)
print("multiplications", 2 * 3 * 4)
print("input bytes", a.nbytes + b.nbytes)
```

Expected output

```text
[[3.0, 3.0, 3.0, 3.0], [12.0, 12.0, 12.0, 12.0]]
(2, 4) 32
multiplications 24
input bytes 72
```

`@` performs matrix multiplication. Each first-row output is zero plus one plus two, giving three. Each second-row output is three plus four plus five, giving twelve. CUDA is NVIDIA's device programming platform. CUDA code needs compatible drivers, runtime and hardware. Framework device APIs can inspect availability before moving tensors. Always retain a CPU path for this course. A cloud notebook supplies a remote interactive environment. Managed ML platforms such as SageMaker, Vertex AI and Azure ML add job submission, tracking, artifacts and deployment. Compare the measured runtime, memory, setup, data location and ongoing resource cost before choosing one. This local exercise makes no cloud account or GPU requirement. A remote restart may discard a notebook's local files, so retain required inputs and outputs in a durable location you control.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>a</code> | <code>[[0, 1, 2], [3, 4, 5]]</code> |
| Line 4 · <code>b</code> | <code>[[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]</code> |
| Line 5 · <code>result</code> | <code>[[3, 3, 3, 3], [12, 12, 12, 12]]</code> |
| Terminal · final line | <code>input bytes 72</code> |

</details>

<a id="lesson-1-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 1.3.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

The approved classifier fitted on a CPU. The 2,304-byte calculation describes its dense input values only. Benchmark full fitting on representative data if a larger problem needs a hardware decision. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

At prediction time the form sends one named record and the server scores three transformed values. The response time also includes validation and communication. A memory calculation for the training matrix cannot establish the browser’s response time. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** There are 96 training rows.

**Check your understanding.** Why are there three numeric columns when the form has two feature fields?

**Try it.** Estimate the dense storage for one transformed request and list one omitted cost.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3-4)

<a id="quiz-1-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Predict the result of a 2 by 2 matrix containing [[1,2],[3,4]] multiplied by a 2 by 1 matrix of ones. Calculate multiplication count and result bytes, then run. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.3.4.md) · [Fresh retry](practice/1.3.4.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can estimate the storage for a numerical input and state what that estimate leaves out** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3.5 · Read, Exchange and Serialize Data](05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip). There you will serialize one valid request and identify an extra field that the service should reject.

<!-- learning-navigation: start 1.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 16 of 17 in this chapter**
> 📍 Course step 24 of 579 · Current lesson 1.3.4
>
> **[Next → 1.3.5 Validate a local data exchange without changing identities](05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)**
>
> [← Previous · 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-4)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.4.png)

<!-- learning-navigation: end 1.3.4 bottom -->
