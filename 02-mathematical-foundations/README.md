<!-- node-id: 2; role: chapter -->
# Mathematical foundations

**By the end of this unit, you can use a small table of outcomes to calculate the squared error of a probability guess.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Learning map** · 2 · Mathematical Foundations. [Full numbered map](../docs/seven-step-coverage.md)

1. **2.1** [Linear algebra: calculate with ordered measurements](01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements)
2. **2.2** [Calculus: measure how a small change matters](02-calculus/README.md#calculus-measure-how-a-small-change-matters)
3. **2.3** [Optimization: choose a setting by a declared objective](03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)
4. **2.4** [Information as surprise and uncertainty](04-information-theory/README.md#information-as-surprise-and-uncertainty)
5. **2.5** [Numerical computing: recognize finite precision](05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)

[Companion files, figures and worked solutions](../docs/companion-files/02.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Mathematical foundations](#lesson-2-part-1) · [2. Work it out · Use a small table of outcomes to calculate the squared error of a probability guess](#lesson-2-part-2) · [3. From the saved model to the browser](#lesson-2-part-3) · [Practice and answers](#lesson-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 1 of 21 in this chapter**
> 📍 Course step 26 of 579 · Current chapter overview 2
>
> **[Next → 2.1 Linear algebra: calculate with ordered measurements](01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements)**
>
> [← Previous · 1.3.5 Validate a local data exchange without changing identities](../01-prerequisites-programming-and-tooling/03-supporting-tools/05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 2 top -->

</details>

<a id="lesson-2-part-1"></a>

<p class="lesson-band"><strong>Chapter 2 / Steps 1–3 · Mathematical foundations</strong></p>

<a id="lesson-2-step-1"></a>

## 1. Introduction: build intuition

Could you check a model with a pencil before trusting its code? On four past calls you can count, multiply and compare a candidate estimate yourself. The chapter uses those operations to explain what a model learns.

A pencil-and-paper rule always predicts a probability of 0.5. How far is it from an observed 1?

<a id="lesson-2-step-2"></a>

## 2. What it is and why it matters

A mathematical model assigns a numerical prediction to stated inputs. We will ask five questions: how inputs are arranged, how an error changes, how a setting is chosen, how uncertainty is measured, and how closely a computer represents the numbers.

<a id="lesson-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Read the arithmetic bridge first if a fraction is unfamiliar. Use algebra to trace a score and calculus to reason about a small adjustment. Simple row counts are often sufficient to spot an input problem before either tool is needed.

> [!NOTE]
> How does a table become a prediction, and how can you check its arithmetic? Build from ordered measurements to slopes, optimization, information and numerical stability. Complete the [arithmetic and notation bridge](../33-math-bridge/README.md) and [array introduction](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md) before the scripts.

All 20 numbered topics and sections have a worked example, local diagram, executable script, fresh practical task, separate solution and retry. Core intuition precedes formal extensions. Allow roughly eight to twelve hours including the exercises.

1. [Linear algebra](01-linear-algebra/README.md)
2. [Calculus](02-calculus/README.md)
3. [Optimization](03-optimization/README.md)
4. [Information theory](04-information-theory/README.md)
5. [Numerical computing](05-numerical-computing/README.md)

At the chapter checkpoint, explain why duplicating a design column changes coefficient identification, verify a chain-rule derivative, justify one constraint, and demonstrate that shifting large softmax scores preserves probabilities. Reattempt those four actions tomorrow using the fresh cases, then again after a week.

[Sources](sources.md) · [Checks and depth limits](review.md) · [All chapters](../docs/chapters.md) · [Home](../README.md)

[Additional worked depth and transfer cases](../docs/foundation-depth-workshop.md)

<a id="lesson-2-part-2"></a>

<p class="lesson-band"><strong>Chapter 2 / Steps 4–5 · Work it out · Use a small table of outcomes to calculate the squared error of a probability guess</strong></p>

<a id="lesson-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

Our two email rows have the same features and opposite outcomes. Any single probability must compromise. A blank count in the phone rows adds a different problem, one of representing an input before calculating. [Source CSV, original synthetic records](../projects/pre-call/data/raw.csv)

<a id="lesson-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose the guess is one half and the outcome is zero. Use this case to use a small table of outcomes to calculate the squared error of a probability guess.

**Worked reasoning.** Square the difference to get one quarter. For an outcome of one the difference changes sign but its square is still one quarter.

**Work it through on paper.** The difference is 0.5. Squaring gives 0.25. For an observed 0 the difference changes sign, but its square still equals 0.25. This gives a reference you can check without software.

Copy the four outcomes into a list. As a pencil-and-paper comparison model, give every row probability 0.5. Its squared error is 0.25 for each call. Averaging the four values gives 0.25. We keep this tiny calculation separate from the fitted classifier.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../projects/pre-call/foundations.py) · [Run instructions](../projects/pre-call/lesson.md)

    rows = read_calls()[:4]
    y = np.array([int(r["subscribed_within_7d"]) for r in rows])
    channels = [r["channel"] for r in rows]
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    print("2   outcomes:", y.tolist(), "mean:", y.mean())

<a id="lesson-2-part-3"></a>

<p class="lesson-band"><strong>Chapter 2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-step-6"></a>

## 6. Show how to apply the concept to a model

The four calls belong to the earliest training group. Use them to understand arithmetic. The real classifier learns from all 96 training calls, with separate later groups for calibration, policy and final testing. Its saved export includes the numbers needed to score a new request. [Training split, model choice, evaluation and frozen export](../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../projects/pre-call/evaluate.py)

<a id="lesson-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

For 1/email the form shows 33.0%. Below you will recover this from the same saved numbers and also explain why the four-row constant guess was 50%. No extra mathematical fields are needed in the request. [Sequence diagram and checked request and response](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../projects/pre-call/index.html) · [Backend](../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../projects/pre-call/service.py)

<a id="lesson-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A mathematical model assigns a numerical prediction to stated inputs.

**Check your understanding.** Why can the four-row constant guess and the fitted probability differ?

**Try it.** Name the four outcomes and check the squared error of a 0.5 guess on one yes and one no.

[Check the shared-project answers](shared-project-answers.md#answer-2)

**You’re ready to continue when you can use a small table of outcomes to calculate the squared error of a probability guess** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.1 · Linear Algebra](01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements). There you will assemble an ordered input vector and trace how it contributes to a score.

<!-- learning-navigation: start 2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 1 of 21 in this chapter**
> 📍 Course step 26 of 579 · Current chapter overview 2
>
> **[Next → 2.1 Linear algebra: calculate with ordered measurements](01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements)**
>
> [← Previous · 1.3.5 Validate a local data exchange without changing identities](../01-prerequisites-programming-and-tooling/03-supporting-tools/05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 2 bottom -->
