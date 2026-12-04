<!-- node-id: 13.3.3; role: section -->
# Compare training orders with a fixed budget

**By the end of this unit, you can test a curriculum order without changing the amount of training.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.3 Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) → 13.3.3 Teach a Model in Order of Difficulty

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.3 · Related Learning Settings](README.md#decide-which-scarce-labels-to-acquire) introduces how to distinguish requesting a label from receiving one.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Compare training orders with a fixed budget](#lesson-13-3-3-part-1) · [2. Work it out · Test a curriculum order without changing the amount of training](#lesson-13-3-3-part-2) · [3. Model and app · What should remain fixed when comparing two training orders?](#lesson-13-3-3-part-3) · [Practice and answers](#lesson-13-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 14 of 14 in this chapter**
> 📍 Course step 255 of 579 · Current lesson 13.3.3
>
> **[Next → 14 Model training and optimization](../../14-model-training-and-optimization/README.md#model-training-and-optimization)**
>
> [← Previous · 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-3)

<!-- learning-navigation: end 13.3.3 top -->

</details>

<a id="lesson-13-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 13.3.3 / Steps 1–3 · Compare training orders with a fixed budget</strong></p>

<a id="lesson-13-3-3-step-1"></a>

## 1. Introduction: build intuition

Show the same calls the same number of times in two runs. Can ordering examples change a finite-budget result?

Compare two training orders using the same customers, starting values and update budget.

<a id="lesson-13-3-3-step-2"></a>

## 2. What it is and why it matters

Define easy examples by distance to the initial prediction before training. Fit the same one-parameter regressor with stochastic steps in two orders, using the same two training observations, learning rate and number of updates. Evaluate both on a separate fixed input. Different final weights after two updates reflect optimization order, not a change of allowed rows.

Curriculum learning presents easier examples first; random order is a comparison. Difficulty may depend on the task or a separate teacher, so declare it without inspecting final labels. Under enough training some differences disappear. A useful curriculum requires consistent budget-matched evidence across seeds and tasks. A favorable result in one small fixture cannot establish universal benefit.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Compare curricula or shuffles with the same examples, budget and evaluation conditions.

<a id="lesson-13-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 13.3.3 / Steps 4–5 · Work it out · Test a curriculum order without changing the amount of training</strong></p>

<a id="lesson-13-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Same allowed training rows. Difficulty from initial residual. Two updates, same rate. Compare on untouched evaluation.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Show the same calls the same number of times in two runs. Use this case to test a curriculum order without changing the amount of training.

**Worked reasoning.** Change only the order from shuffled to easy-first, then compare on the same held-out calls.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>training</code> | <code>[[1, 1], [2, 2]]</code> |
| Line 8 · <code>easy_first</code> | <code>[[1, 1], [2, 2]]</code> |
| Line 9 · <code>random_order</code> | <code>[[1, 1], [2, 2]]</code> |
| Terminal · final line | <code>[(2.0, 2.0), (1.0, 1.0)] 0.84 0.48</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.3.py`.

```python
import random
training = [(1.,1.),(2.,2.)]
def fit(rows):
    w = 0.
    for x,y in rows:
        w -= .1 * 2*(w*x-y)*x
    return w
easy_first = sorted(training,key=lambda row: abs(row[1]))
random_order = training.copy()
random.Random(1).shuffle(random_order)
for order in [easy_first,random_order]:
    w = fit(order)
    print(order, round(w,6), round(abs(3.-w*3.),6))
```

Expected output

```text
[(1.0, 1.0), (2.0, 2.0)] 0.84 0.48
[(2.0, 2.0), (1.0, 1.0)] 0.84 0.48
```

**Read the result.** Both orders yield weight 0.84 and error 0.48 on this example. The fixed budget and matched inputs make a meaningful comparison possible, including a tie.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-13-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 13.3.3 / Steps 6–7 · Model and app · What should remain fixed when comparing two training orders?</strong></p>

<a id="lesson-13-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Compare two training orders using the same customers, starting values and update budget. Reserve later customer cohorts for the frozen evaluation.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reserve later customer cohorts for the frozen evaluation.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-13-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Reverse the declared easy-first order by hand. Compare final weight and evaluation error under the same two-update budget. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.3.md) · [Fresh retry](practice/13.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare two training orders using the same customers, starting values and update budget. Reserve later customer cohorts for the frozen evaluation.

**Check your understanding.** What should remain fixed when comparing two training orders?

**Try it.** How would you test whether easy-first ordering helps without giving it a larger training budget?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-3-3)

**You’re ready to continue when you can test a curriculum order without changing the amount of training** on the closing exercise and explain how you checked your answer.

**Next unit.** [14 · Model Training and Optimization](../../14-model-training-and-optimization/README.md#model-training-and-optimization). There you will predict how moving a probability toward its observed answer changes training loss.

<!-- learning-navigation: start 13.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 14 of 14 in this chapter**
> 📍 Course step 255 of 579 · Current lesson 13.3.3
>
> **[Next → 14 Model training and optimization](../../14-model-training-and-optimization/README.md#model-training-and-optimization)**
>
> [← Previous · 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.3.png)

<!-- learning-navigation: end 13.3.3 bottom -->
