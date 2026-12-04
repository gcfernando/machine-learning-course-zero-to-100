<!-- node-id: 1; role: chapter -->
# Programming and tooling

**By the end of this unit, you can separate the work Python does during training from the work it repeats for one incoming call.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Learning map** · [All seven-step lessons and planned units](../docs/seven-step-coverage.md) → 1 · Prerequisites: Programming and Tooling.

1. **1.1** [Python for Machine Learning](01-python-for-machine-learning/README.md)
2. **1.2** [Core Scientific Libraries](02-core-scientific-libraries/README.md)
3. **1.3** [Supporting Tools](03-supporting-tools/README.md)

Start after the [orientation](../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../projects/pre-call/lesson.md#run-the-project).

[Companion files, figures and worked solutions](../docs/companion-files/01.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Programming and tooling](#lesson-1-part-1) · [2. Work it out · Separate the work Python does during training from the work it repeats for one incoming call](#lesson-1-part-2) · [3. From the saved model to the browser](#lesson-1-part-3) · [Practice and answers](#lesson-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 1 of 17 in this chapter**
> 📍 Course step 9 of 579 · Current chapter overview 1
>
> **[Next → 1.1 Trace a running parcel total](01-python-for-machine-learning/README.md#python-for-machine-learning)**
>
> [← Previous · 0.7 Check a lesson before trusting its result](../00-start-here-and-choose-a-learning-path/07-production-and-review/README.md#check-a-lesson-before-trusting-its-result)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 1 top -->

</details>

<a id="lesson-1-part-1"></a>

<p class="lesson-band"><strong>Chapter 1 / Steps 1–3 · Programming and tooling</strong></p>

<a id="lesson-1-step-1"></a>

## 1. Introduction: build intuition

A sheet of four call records fits on a desk. A program can follow the same instructions on four hundred. You will turn a row into a typed record, run a calculation and trace a mistake back to its source.

The four recorded outcomes, in order, are 1, 0, 0 and 1. What should the running counter display?

<a id="lesson-1-step-2"></a>

## 2. What it is and why it matters

A program is an ordered set of instructions. A tool helps you write, run, inspect or share those instructions. Here the input is a CSV, a text file with comma-separated fields. The output of our first calculation is the number of positive outcomes.

<a id="lesson-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Work by hand on four calls to decide what the program should do. Use Python once your steps are precise. A program repeats an ambiguous instruction just as faithfully as a clear one.

> [!NOTE]
> How can you make a small program repeat the same calculation reliably? Begin after [running your first prediction](../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md). Review [counting and units](../33-math-bridge/01-arithmetic/README.md) whenever the arithmetic needs another pass.

You will trace a loop, name a reusable calculation, read a saved input, and recover from an error. Read [Python for machine learning](01-python-for-machine-learning/README.md), then its two linked sections. Allow 45 minutes for reading, 30 for coding and 45 for exercises in this first topic. Script compute time is under one second for these tiny inputs on the build machine, apart from starting the test runner.

At the checkpoint, write and run a changed input without opening its answer. Explain the output and fix one deliberate error. Record a fresh attempt tomorrow and after one week.

[Home](../README.md)

Continue with [core scientific libraries](02-core-scientific-libraries/README.md) and [supporting tools](03-supporting-tools/README.md).

## Added chapter coverage

[Efficient numerical work](01-python-for-machine-learning/02-efficient-numerical-code.md), [library interfaces](02-core-scientific-libraries/04-machine-learning-libraries.md), [array memory](02-core-scientific-libraries/05-array-and-table-operations.md), [development environments](03-supporting-tools/01-development-environment.md) and [compute choices](03-supporting-tools/04-compute-environments.md) extend the first examples. The earlier array, table, plotting, Git and SQL pages now include further worked programs. Install dependencies using this chapter's requirements.txt.

[Completion evidence and remaining reviews](completion-review.md) · [Sources](completion-sources.md)

Use the [Windows and Linux setup checks](../docs/setup-release-review.md) to verify the selected interpreter, Unicode paths and installed dependency profiles. The initial checker needs only Python.

<a id="lesson-1-part-2"></a>

<p class="lesson-band"><strong>Chapter 1 / Steps 4–5 · Work it out · Separate the work Python does during training from the work it repeats for one incoming call</strong></p>

<a id="lesson-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The target sequence is 1, 0, 0, 1. Its sum is two subscriptions. The blanks belong to the count column. Discarding every row with a blank input would throw away known answers. [Actual source rows, CSV lines 2–5](../projects/pre-call/data/raw.csv)

<a id="lesson-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Should a new caller change what a missing count means?

**Worked reasoning.** Read the saved replacement during prediction. Learning that replacement belongs to training.

**Work it through on paper.** Start at zero. The successive totals are 1, 1, 1 and 2. A loop over four rows should visit each record once, including rows that add nothing.

Read the header, select the target by name, convert its text to a whole number and count. Four raw text fields become four integer outcomes. Compare the program’s list with the four cells before doing more arithmetic.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../projects/pre-call/programming.py)

    rows = read_calls()[:4]
    # The first four source rows are valid original calls, before any appended replays.
    targets = [int(row["subscribed_within_7d"]) for row in rows]
    print("1   records, targets:", len(rows), targets)

<a id="lesson-1-part-3"></a>

<p class="lesson-band"><strong>Chapter 1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-step-6"></a>

## 6. Show how to apply the concept to a model

The training program applies that distinction to 96 training targets. It passes features and targets separately. The saved model can then accept a request without the outcome. [Shared training, split, evaluation and persistence](../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../projects/pre-call/evaluate.py)

<a id="lesson-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Try a blank count and phone. The client preserves the blank, the backend validates it and the saved model fills it, yielding 29.5%. Coding a default of zero at the form would change the score before the model even saw the request. [Sequence diagram and complete example request and response](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../projects/pre-call/index.html) · [Backend](../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../projects/pre-call/service.py)

<a id="lesson-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read the header, select the target by name, convert its text to a whole number and count.

**Check your understanding.** Why can a row with an unknown count still help train this model?

**Try it.** Write the four outcomes in order. Describe one operation performed during training that should never run when the form is submitted.

[Check the shared-project answers](shared-project-answers.md#answer-1)

**You’re ready to continue when you can separate the work Python does during training from the work it repeats for one incoming call** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.1 · Python for Machine Learning](01-python-for-machine-learning/README.md#python-for-machine-learning). There you will trace a running total through a list of call outcomes.

<!-- learning-navigation: start 1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 1 of 17 in this chapter**
> 📍 Course step 9 of 579 · Current chapter overview 1
>
> **[Next → 1.1 Trace a running parcel total](01-python-for-machine-learning/README.md#python-for-machine-learning)**
>
> [← Previous · 0.7 Check a lesson before trusting its result](../00-start-here-and-choose-a-learning-path/07-production-and-review/README.md#check-a-lesson-before-trusting-its-result)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 1 bottom -->
