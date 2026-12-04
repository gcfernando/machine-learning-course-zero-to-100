<!-- node-id: 1.1; role: topic -->
# Python for machine learning

**By the end of this unit, you can trace a running total through a list of call outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → 1.1 Python for Machine Learning

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.1 · Python for Machine Learning.

1. **1.1.1** [Language Fundamentals](01-language-fundamentals.md)
2. **1.1.2** [Writing Efficient Numerical Code](02-efficient-numerical-code.md)
3. **1.1.3** [Trace, Debug and Test a Python Program](03-trace-debug-test.md)

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1 · Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) introduces how to separate the work Python does during training from the work it repeats for one incoming call.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Python for machine learning](#lesson-1-1-part-1) · [2. Work it out · Trace a running total through a list of call outcomes](#lesson-1-1-part-2) · [3. From the saved model to the browser](#lesson-1-1-part-3) · [Practice and answers](#lesson-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 2 of 17 in this chapter**
> 📍 Course step 10 of 579 · Current lesson 1.1
>
> **[Next → 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)**
>
> [← Previous · 1 Programming and tooling](../README.md#programming-and-tooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1)

<!-- learning-navigation: end 1.1 top -->

</details>

<a id="lesson-1-1-part-1"></a>

<p class="lesson-band"><strong>Topic 1.1 / Steps 1–3 · Python for machine learning</strong></p>

<a id="lesson-1-1-step-1"></a>

## 1. Introduction: build intuition

Imagine ticking a counter as you read down the call sheet. A Python loop lets the computer make exactly one tick decision for each call. You’ll be able to predict the intermediate totals.

<a id="lesson-1-1-step-2"></a>

## 2. What it is and why it matters

A loop repeats a block of instructions. An accumulator is a variable that keeps a running value. Start it at zero before visiting any calls, then add each observed 0 or 1.

<a id="lesson-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use a loop when you want to inspect each step. Use a single sum when the only question is the final total. A count of rows answers how many opportunities were recorded, a different question from how many led to subscription.

<a id="lesson-1-1-part-2"></a>

<p class="lesson-band"><strong>Topic 1.1 / Steps 4–5 · Work it out · Trace a running total through a list of call outcomes</strong></p>

<a id="lesson-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first and fourth rows contain 1. The middle two contain 0. A running count of opportunities would end at four even though just two were positive. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start with zero and read the outcomes 1, 0, 0, 1. Use this case to trace a running total through a list of call outcomes.

**Worked reasoning.** What does adding the second entry do? Adding zero leaves the total at one. Only the last entry raises it to two.

Manually start at 0. After the first row the total is 1. Adding 0 twice leaves it at 1. Adding the last 1 takes it to 2. In programming.py follow the indented lines under `for outcome in targets`. Resetting the accumulator inside the loop would erase the earlier evidence.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.1**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    total = 0
    trace = []
    for outcome in targets:
        total += outcome
        trace.append(total)
    print("1.1 running positives:", trace)

### Miniature worked example and further practice

How many parcels are in three orders? You need to run a saved script from Chapter 32 and add whole counts from the Chapter 33 bridge. Python repeats a written calculation so that you can check each stage of a data job.

The orders hold 2, 4 and 6 items. Begin with zero items counted. Add 2 to get 2. Add 4 to get 6. Add 6 to get 12 parcels. A running total is the total after each step.

![After reading 2 items the total is 2. After 4 more it is 6. After 6 more it is 12 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/batch.png)

Start with the top bar. Its label names the first input. Read down the chart and compare the bar lengths to see the running total rise from 2 to 6 to 12 parcels across the three orders.

From the folder containing the course README run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/batch.py`. The [saved script](examples/batch.py) contains these lines.

```python
counts = [2, 4, 6]
total = 0
for count in counts:
    total = total + count
    print("running total", total)
print("parcels", total)
```

Expected output

```text
running total 2
running total 6
running total 12
parcels 12
```

Square brackets store an ordered list. A comma separates its entries. The first line associates that list with the name `counts`. `total = 0` starts the count at zero. `for` repeats the four-space-indented block for each list entry in order. The colon begins that block. `count` takes each current value. The next assignment reads the previous total, adds the current count, then stores the new total. `print` displays the label in quotation marks followed by that number. The last line has no leading indentation, so it runs once after the loop. Moving that line into the loop would print three final labels before the job had finished.

Try changing only 6 to 8. Predict totals 2, 6 and 14, then run. If Python reports an indentation error, align both repeated actions four spaces after `for`. Keep the final print aligned with `for`.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[2, 4, 6]</code> |
| Line 2 · <code>total</code> | <code>0</code> |
| Terminal · final line | <code>parcels 12</code> |

</details>

<a id="lesson-1-1-part-3"></a>

<p class="lesson-band"><strong>Topic 1.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

A baseline probability uses the number of positives divided by the number of training calls. Counting once per accepted training row gives 28 divided by 96. Counting a replay twice changes the weight of an outcome. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The deployed app scores one call at a time. Clicking Estimate twice must not increment the training counter. Identical 1/email submissions use the frozen model and both return about 0.33007. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Manually start at 0.

**Check your understanding.** Where should the accumulator be initialized?

**Try it.** Write the list of running totals if you process the four rows in reverse order. Then omit the last row of the original sequence and compare.

[Check the shared-project answers](../shared-project-answers.md#answer-1-1)

<a id="quiz-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A new batch holds 1, 3 and 5 items. Change the saved script or a personal copy. Before running, write the three running totals. Run it and explain why the last total equals the last printed parcel count. Produce all four lines. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Carry the previous total into the next addition.

</details>

[Worked answer](solutions/1.1.md) · [Fresh retry](practice/1.1.md)

**Ready?** Continue when you can predict and reproduce every running total and explain where the update repeats. Otherwise revisit the left-to-right bars and try the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md) · [Research](sources.md)


[Efficient numerical code](02-efficient-numerical-code.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can trace a running total through a list of call outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.1.1 · Language Fundamentals](01-language-fundamentals.md#language-fundamentals). There you will represent an unknown count and a measured zero in Python and in a request.

<!-- learning-navigation: start 1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 2 of 17 in this chapter**
> 📍 Course step 10 of 579 · Current lesson 1.1
>
> **[Next → 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)**
>
> [← Previous · 1 Programming and tooling](../README.md#programming-and-tooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/batch.png)

<!-- learning-navigation: end 1.1 bottom -->
