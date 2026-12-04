<!-- node-id: 13.3.1; role: section -->
# Evaluate before each incremental update

**By the end of this unit, you can evaluate an online prediction before learning from its eventual outcome.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.3 Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) → 13.3.1 Online, Incremental and Continual Learning

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.3 · Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) introduces how to distinguish requesting a label from receiving one.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluate before each incremental update](#lesson-13-3-1-part-1) · [2. Work it out · Evaluate an online prediction before learning from its eventual outcome](#lesson-13-3-1-part-2) · [3. Model and app · Which comes first in an incremental evaluation, prediction or update?](#lesson-13-3-1-part-3) · [Practice and answers](#lesson-13-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 12 of 14 in this chapter**
> 📍 Course step 253 of 579 · Current lesson 13.3.1
>
> **[Next → 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)**
>
> [← Previous · 13.3 Decide which scarce labels to acquire](README.md#decide-which-scarce-labels-to-acquire)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-1)

<!-- learning-navigation: end 13.3.1 top -->

</details>

<a id="lesson-13-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 13.3.1 / Steps 1–3 · Evaluate before each incremental update</strong></p>

<a id="lesson-13-3-1-step-1"></a>

## 1. Introduction: build intuition

Record today’s prediction. Did the model predict before seeing the answer?

Make a prediction before incorporating the newly available outcome.

<a id="lesson-13-3-1-step-2"></a>

## 2. What it is and why it matters

Prequential evaluation predicts an arriving observation, records its outcome once available and only then updates. Delayed labels stay pending; a performance report must disclose coverage. An incremental API updates an existing estimator, while continual learning additionally addresses changing tasks and retention.

A model can forget earlier tasks when trained only on recent examples. Replay mixes retained examples into later updates, but memory limits and consent/retention policies matter. The running-mean toy below predicts before updating and compares errors with a constant baseline. A sudden change from0 to10 reveals adaptation lag. Replay and drift detection require separate, budget-matched comparisons.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Evaluate each prediction before updating an incremental learner on its newly released outcome.

<a id="lesson-13-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 13.3.1 / Steps 4–5 · Work it out · Evaluate an online prediction before learning from its eventual outcome</strong></p>

<a id="lesson-13-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Stream0,0,10,10. Predict before seeing each label. Errors0,0,10,6.666667. Update running mean after scoring.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Record today’s prediction. Use this case to evaluate an online prediction before learning from its eventual outcome.

**Worked reasoning.** When the label arrives, score the recorded prediction and only then update the model. Reversing the order leaks the answer.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>stream</code> | <code>[0, 0, 10, 10]</code> |
| Line 2 · <code>mean</code> | <code>0</code> |
| Line 2 · <code>count</code> | <code>0</code> |
| Terminal · final line | <code>4.166667</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.1.py`.

```python
stream = [0.,0.,10.,10.]
mean, count = 0., 0
errors = []
for truth in stream:
    prediction = mean
    errors.append(abs(truth-prediction))
    count += 1
    mean += (truth-mean)/count
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6))
```

Expected output

```text
[0.0, 0.0, 10.0, 6.666667]
4.166667
```

**Read the result.** Read the error at each step before allowing the new observation to update the rule. Averaging the four printed errors gives about 4.17. Updating first would let the example influence its own prediction.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-13-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 13.3.1 / Steps 6–7 · Model and app · Which comes first in an incremental evaluation, prediction or update?</strong></p>

<a id="lesson-13-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Make a prediction before incorporating the newly available outcome. Updating first lets the answer influence its own evaluation.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Updating first lets the answer influence its own evaluation.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-13-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use stream[0,10,10,10]. Compute predictions and mean absolute error in evaluation-before-update order. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.1.md) · [Fresh retry](practice/13.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Make a prediction before incorporating the newly available outcome. Updating first lets the answer influence its own evaluation.

**Check your understanding.** Which comes first in an incremental evaluation, prediction or update?

**Try it.** To measure an online learner, should a newly arrived outcome update the model before or after evaluating its earlier prediction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-3-1)

**You’re ready to continue when you can evaluate an online prediction before learning from its eventual outcome** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.3.2 · Meta-Learning, Domain Generalization and Federated Learning](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients). There you will weight client updates according to the agreed unit of influence.

<!-- learning-navigation: start 13.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 12 of 14 in this chapter**
> 📍 Course step 253 of 579 · Current lesson 13.3.1
>
> **[Next → 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)**
>
> [← Previous · 13.3 Decide which scarce labels to acquire](README.md#decide-which-scarce-labels-to-acquire)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.1.png)

<!-- learning-navigation: end 13.3.1 bottom -->
