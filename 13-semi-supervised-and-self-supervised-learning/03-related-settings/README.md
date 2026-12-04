<!-- node-id: 13.3; role: topic -->
# Decide which scarce labels to acquire

**By the end of this unit, you can distinguish requesting a label from receiving one.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → 13.3 Related Learning Settings

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 13.3.1 | Section | [Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update) |
| 13.3.2 | Section | [Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients) |
| 13.3.3 | Section | [Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13 · Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) introduces how to design a label-scarce experiment while preserving genuine outcomes for evaluation.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Decide which scarce labels to acquire](#lesson-13-3-part-1) · [2. Work it out · Distinguish requesting a label from receiving one](#lesson-13-3-part-2) · [3. Model and app · Why evaluate active label acquisition on an independent sample?](#lesson-13-3-part-3) · [Practice and answers](#lesson-13-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 11 of 14 in this chapter**
> 📍 Course step 252 of 579 · Current lesson 13.3
>
> **[Next → 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)**
>
> [← Previous · 13.2.3 Freeze representations for a linear probe](../02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3)

<!-- learning-navigation: end 13.3 top -->

</details>

<a id="lesson-13-3-part-1"></a>

<p class="lesson-band"><strong>Topic 13.3 / Steps 1–3 · Decide which scarce labels to acquire</strong></p>

<a id="lesson-13-3-step-1"></a>

## 1. Introduction: build intuition

Selecting a call for review creates a task. Which uncertainty deserves review?

Choose which unknown labels would teach the model most, then evaluate on an independently labeled sample.

<a id="lesson-13-3-step-2"></a>

## 2. What it is and why it matters

Active learning can request a label for the case closest to a decision boundary. Query-by-committee requests cases on which models disagree; diversity sampling avoids spending every query on near duplicates. Uncertainty selection changes the labeled population, so keep an independent audit set for performance claims.

Weak supervision combines noisy labeling rules with abstentions. Positive-unlabeled learning distinguishes known positives from examples whose status is unknown; treating all unlabeled rows as negative can bias results. Few-shot learning uses a handful of task examples, while zero-shot transfer uses a specified description or other prior knowledge without fitting on task labels. Their evaluation must reflect the actual task and support examples available.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Use active selection when obtaining a real label is costly. Keep selected-but-unobserved cases distinct.

<a id="lesson-13-3-part-2"></a>

<p class="lesson-band"><strong>Topic 13.3 / Steps 4–5 · Work it out · Distinguish requesting a label from receiving one</strong></p>

<a id="lesson-13-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![A .9,B .51,C .2. Closest to .5 is B. Request expert label. Keep independent audit cases.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Selecting a call for review creates a task. Use this case to distinguish requesting a label from receiving one.

**Worked reasoning.** Until the reviewer supplies a verified answer, keep its label missing.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>scores</code> | <code>{&#x27;A&#x27;: 0.9, &#x27;B&#x27;: 0.51, &#x27;C&#x27;: 0.2}</code> |
| Line 2 · <code>query</code> | <code>&#x27;B&#x27;</code> |
| Line 4 · <code>known</code> | <code>{&#x27;P1&#x27;: &#x27;positive&#x27;, &#x27;U1&#x27;: &#x27;unlabeled&#x27;}</code> |
| Terminal · final line | <code>unlabeled</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.py`.

```python
scores = {"A": .9, "B": .51, "C": .2}
query = min(scores,key=lambda key: abs(scores[key]-.5))
print(query)
known = {"P1": "positive", "U1": "unlabeled"}
print(known["U1"])
```

Expected output

```text
B
unlabeled
```

**Read the result.** B is selected for annotation. Its status still reads unlabeled because selecting a question does not supply its answer. Record the observed label only after annotation.

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-13-3-part-3"></a>

<p class="lesson-band"><strong>Topic 13.3 / Steps 6–7 · Model and app · Why evaluate active label acquisition on an independent sample?</strong></p>

<a id="lesson-13-3-step-6"></a>

## 6. Show how to apply the concept to a model

Choose which unknown labels would teach the model most, then evaluate on an independently labeled sample.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Choose which unknown labels would teach the model most, then evaluate on an independently labeled sample.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-13-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set B=.8 and C=.49. Which uncertainty query wins? Explain why it cannot stand in for a random audit sample. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.md) · [Fresh retry](practice/13.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md)
- [13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md)
- [13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md)

<a id="lesson-13-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose which unknown labels would teach the model most, then evaluate on an independently labeled sample.

**Check your understanding.** Why evaluate active label acquisition on an independent sample?

**Try it.** An annotation queue selects a call for follow-up. At selection time should its missing outcome become a positive label?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-3)

**You’re ready to continue when you can distinguish requesting a label from receiving one** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.3.1 · Online, Incremental and Continual Learning](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update). There you will evaluate an online prediction before learning from its eventual outcome.

<!-- learning-navigation: start 13.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 11 of 14 in this chapter**
> 📍 Course step 252 of 579 · Current lesson 13.3
>
> **[Next → 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)**
>
> [← Previous · 13.2.3 Freeze representations for a linear probe](../02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.png)

<!-- learning-navigation: end 13.3 bottom -->
