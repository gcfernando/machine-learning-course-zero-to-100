<!-- node-id: 1.2; role: topic -->
# Choose a tool for a small table

**By the end of this unit, you can choose a Python library for reading a table, calculating a number or drawing a figure.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → 1.2 Core Scientific Libraries

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2 · Core Scientific Libraries.

1. **1.2.1** [NumPy](01-numpy.md)
2. **1.2.2** [pandas and Polars](02-pandas-and-polars.md)
3. **1.2.3** [Visualization Libraries](03-visualization-libraries.md)
4. **1.2.4** [Machine Learning Libraries](04-machine-learning-libraries.md)
5. **1.2.5** [Reason About Array and Table Operations](05-array-and-table-operations.md)

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1 · Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) introduces how to separate the work Python does during training from the work it repeats for one incoming call.

**Before you start.** A table organizes observations in rows and fields in columns. An array holds values in numbered positions. [Revisit 1.1 · Python for Machine Learning](../01-python-for-machine-learning/README.md#python-for-machine-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a tool for a small table](#lesson-1-2-part-1) · [2. Work it out · Choose a Python library for reading a table, calculating a number or drawing a figure](#lesson-1-2-part-2) · [3. From the saved model to the browser](#lesson-1-2-part-3) · [Practice and answers](#lesson-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 6 of 17 in this chapter**
> 📍 Course step 14 of 579 · Current lesson 1.2
>
> **[Next → 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)**
>
> [← Previous · 1.1.3 Diagnose and recover from file, import and type errors](../01-python-for-machine-learning/03-trace-debug-test.md#trace-debug-and-test-a-python-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2)

<!-- learning-navigation: end 1.2 top -->

</details>

<a id="lesson-1-2-part-1"></a>

<p class="lesson-band"><strong>Topic 1.2 / Steps 1–3 · Choose a tool for a small table</strong></p>

<a id="lesson-1-2-step-1"></a>

## 1. Introduction: build intuition

You have a set of calls, a calculator and a drawing pad. In Python different libraries play those roles. You’ll decide which representation helps answer a particular question about the same four rows.

<a id="lesson-1-2-step-2"></a>

## 2. What it is and why it matters

A library is reusable code. NumPy handles arrays of numbers, pandas and Polars handle named tables, Matplotlib and Seaborn draw figures, and scikit-learn fits and evaluates models. A mean is a sum divided by the number of included values.

<a id="lesson-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use labels to select named fields and positions for numerical operations. Check the names and order when moving from one representation to the other.

Keep names attached while reading and filtering records. Extract an array for a numerical operation once you know what each position means. Plot the result when a pattern is easier to see than to read. A table lookup needs no model training.

<a id="lesson-1-2-part-2"></a>

<p class="lesson-band"><strong>Topic 1.2 / Steps 4–5 · Work it out · Choose a Python library for reading a table, calculating a number or drawing a figure</strong></p>

<a id="lesson-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four calls have different IDs, two channels and four known outcomes. Averaging the numeric target is meaningful. Averaging an ID or treating phone and email as magnitudes would have no interpretable unit. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What should happen before drawing the email outcomes?

**Worked reasoning.** Select the email rows from the table, extract the numerical outcomes, then plot them with labels.

Select the target by name. Convert the four 0/1 strings into numbers, sum to 2 and divide by 4, giving 0.5. The script’s `values.mean()` reproduces this calculation. Keep the four call IDs nearby so that a later filter can be checked.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    print("1.2 observed share:", values.mean())

### Miniature worked example and further practice

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

How many parcels did two vans carry? You need the lists, variables and function calls from §1.1.1 and the addition from §33.1.1. A library is saved code you can import. Begin with ordinary Python so the data has meaning before a new library takes over.

Van A carried two parcels and van B carried five. Count on from two by five steps to get seven. The two counts form one column of two rows. A numerical library can calculate on that column, a table library can keep the van names beside it, and a plotting library can make a picture. Each starts from the same two counts.

![Van A = 2 parcels; Van B = 5 parcels; Total = 7 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2.png)

Read the boxes from top to bottom. Total = 7 parcels is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2.py](examples/1-2.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2.py`.

```python
counts = [2, 5]
print(len(counts))
print(sum(counts))
```

The expected terminal output is

```text
2
7
```

len counts the entries and prints 2 vans. sum adds their values and prints 7 parcels. Change the second count from 5 to 6. The number of vans stays 2 and the total becomes 8. If you type Sum with a capital S, Python reports an unknown name. Built-in names use the spelling shown here.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[2, 5]</code> |
| Terminal · final line | <code>7</code> |

</details>

<a id="lesson-1-2-part-3"></a>

<p class="lesson-band"><strong>Topic 1.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

scikit-learn receives an ordered pair of features for each call. It learns the model on the first cohort. The four-row mean belongs to an inspection exercise; the baseline uses all 96 training outcomes. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The server can read saved numbers without importing the entire training toolkit. For 1/email it returns the same learned probability that scikit-learn produced. The client needs only the JSON result to show 33.0%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Select the target by name.

**Check your understanding.** Which representation would you use to look up an event by column name?

**Try it.** Choose a tool for each of three tasks: filter email rows, calculate the mean of an integer array, and plot the retained outcomes.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2)

<a id="quiz-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Three vans carried 1, 4 and 6 parcels. Change the list, run both calculations and explain why the two outputs measure different things.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Count entries before adding their contents.

</details>

[Worked answer](solutions/1-2.md) · [Fresh retry](practice/1-2.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


## Install the tested libraries

From the course folder run the command below with the same Python interpreter used for examples. Library installation requires a network connection when wheels are absent from the local cache. The scripts use local synthetic data after setup.

```powershell
python -m pip install numpy==2.2.3 pandas==2.2.3 matplotlib==3.10.0
```

Run each section before continuing. This batch teaches array basics, table filtering and a saved plot. The remaining subject inventory for these sections is recorded in the source and scope log.


[Machine-learning library families](04-machine-learning-libraries.md) · [Array shape, ownership and memory](05-array-and-table-operations.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can choose a Python library for reading a table, calculating a number or drawing a figure** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.2.1 · NumPy](01-numpy.md#read-an-array-by-row-and-column). There you will write a channel as an ordered row of numerical indicators.

<!-- learning-navigation: start 1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 6 of 17 in this chapter**
> 📍 Course step 14 of 579 · Current lesson 1.2
>
> **[Next → 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)**
>
> [← Previous · 1.1.3 Diagnose and recover from file, import and type errors](../01-python-for-machine-learning/03-trace-debug-test.md#trace-debug-and-test-a-python-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2.png)

<!-- learning-navigation: end 1.2 bottom -->
