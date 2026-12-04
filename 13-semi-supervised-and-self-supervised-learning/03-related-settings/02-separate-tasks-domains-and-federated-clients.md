<!-- node-id: 13.3.2; role: section -->
# Separate tasks, domains and federated clients

**By the end of this unit, you can weight client updates according to the agreed unit of influence.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.3 Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) → 13.3.2 Meta-Learning, Domain Generalization and Federated Learning

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.3 · Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) introduces how to distinguish requesting a label from receiving one.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Separate tasks, domains and federated clients](#lesson-13-3-2-part-1) · [2. Work it out · Weight client updates according to the agreed unit of influence](#lesson-13-3-2-part-2) · [3. Model and app · Does a domain defined by channel also identify a federated client?](#lesson-13-3-2-part-3) · [Practice and answers](#lesson-13-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 13 of 14 in this chapter**
> 📍 Course step 254 of 579 · Current lesson 13.3.2
>
> **[Next → 13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)**
>
> [← Previous · 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-2)

<!-- learning-navigation: end 13.3.2 top -->

</details>

<a id="lesson-13-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 13.3.2 / Steps 1–3 · Separate tasks, domains and federated clients</strong></p>

<a id="lesson-13-3-2-step-1"></a>

## 1. Introduction: build intuition

One site has one call and another has three. What is the evaluation unit?

Treating channels as domains changes the question to transfer across channels.

<a id="lesson-13-3-2-step-2"></a>

## 2. What it is and why it matters

One-shot learning uses one labeled support example per class or task as declared. Meta-learning trains across tasks to improve adaptation to a new task. Multiple-instance learning supplies a label for a bag whose members have unknown labels. Domain generalization tests a held-out environment without adapting to its test labels. These require different partitions.

Federated learning leaves local records on clients and aggregates updates. A client with two observations and another with six need sample-weighted averaging to reproduce their combined mean when that is the declared objective. Equal-client weighting targets a different population. Updates can reveal information; keeping raw records local alone does not establish privacy. Secure aggregation, threat models and differential privacy require explicit assumptions and accounting. Uneven client distributions also make local and global performance differ.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Choose task, domain or client comparisons according to the actual differences between data sources.

<a id="lesson-13-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 13.3.2 / Steps 4–5 · Work it out · Weight client updates according to the agreed unit of influence</strong></p>

<a id="lesson-13-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![Client1:2 records mean1. Client2:6 records mean3. Sample-weighted mean2.5. Equal-client mean2.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One site has one call and another has three. Use this case to weight client updates according to the agreed unit of influence.

**Worked reasoning.** Giving every call equal weight assigns the sites one quarter and three quarters respectively.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>clients</code> | <code>[[2, 1], [6, 3]]</code> |
| Line 2 · <code>weighted</code> | <code>2.5</code> |
| Line 3 · <code>equal</code> | <code>2</code> |
| Terminal · final line | <code>client squared errors [2.25, 0.25]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.2.py`.

```python
clients = [(2,1.),(6,3.)]
weighted = sum(n*value for n,value in clients)/sum(n for n,value in clients)
equal = sum(value for n,value in clients)/len(clients)
print(weighted,equal)
print("client squared errors", [(weighted-value)**2 for n,value in clients])
```

Expected output

```text
2.5 2.0
client squared errors [2.25, 0.25]
```

**Read the result.** The client with six records has three times the weight of the client with two. The weighted value is (2×1 + 6×3)/8 = 2.5. The two client errors show whose local value it approximates better.

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-13-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 13.3.2 / Steps 6–7 · Model and app · Does a domain defined by channel also identify a federated client?</strong></p>

<a id="lesson-13-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Treating channels as domains changes the question to transfer across channels. A channel field supplies no evidence of separate federated clients.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A channel field supplies no evidence of separate federated clients.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-13-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change second client mean to five. Compute weighted and equal-client means and explain their objectives. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.2.md) · [Fresh retry](practice/13.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Treating channels as domains changes the question to transfer across channels. A channel field supplies no evidence of separate federated clients.

**Check your understanding.** Does a domain defined by channel also identify a federated client?

**Try it.** One client has two labeled calls and another has six. What weights give equal influence to each call in an aggregate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-3-2)

**You’re ready to continue when you can weight client updates according to the agreed unit of influence** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.3.3 · Teach a Model in Order of Difficulty](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget). There you will test a curriculum order without changing the amount of training.

<!-- learning-navigation: start 13.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 13 of 14 in this chapter**
> 📍 Course step 254 of 579 · Current lesson 13.3.2
>
> **[Next → 13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)**
>
> [← Previous · 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.2.png)

<!-- learning-navigation: end 13.3.2 bottom -->
