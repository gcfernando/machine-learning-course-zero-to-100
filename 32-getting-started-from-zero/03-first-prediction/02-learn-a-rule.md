<!-- node-id: 32.3.2; role: section -->
# Learn a rule from examples

**By the end of this unit, you can distinguish using a given rule from learning a rule from examples.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → [32.3 First Prediction Exercise](README.md#choose-an-action-from-an-item-count) → 32.3.2 Learn a Rule From Examples

**Build on the parent lesson.** [32.3 · First Prediction Exercise](README.md#choose-an-action-from-an-item-count) introduces how to apply one simple decision rule to a value on either side of its boundary.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Learn a rule from examples](#lesson-32-3-2-part-1) · [2. Work it out · Distinguish using a given rule from learning a rule from examples](#lesson-32-3-2-part-2) · [3. Model and app · How does a learned rule differ from a constant reference learned from training counts?](#lesson-32-3-2-part-3) · [Practice and answers](#lesson-32-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 8 of 10 in this chapter**
> 📍 Course step 501 of 579 · Current lesson 32.3.2
>
> **[Next → 32.4 Plan a useful second attempt](../04-entry-diagnostic/README.md#plan-a-useful-second-attempt)**
>
> [← Previous · 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-3-2)

<!-- learning-navigation: end 32.3.2 top -->

</details>

<a id="lesson-32-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 32.3.2 / Steps 1–3 · Learn a rule from examples</strong></p>

<a id="lesson-32-3-2-step-1"></a>

## 1. Introduction: build intuition

If someone hands you the cutoff, you can act without training examples. Can known examples help us choose a rule?

A learned rule uses examples to choose its numbers.

<a id="lesson-32-3-2-step-2"></a>

## 2. What it is and why it matters

You will compare three thresholds. A threshold is the smallest count that produces Yes. Begin after the five-order exercise. Choosing a threshold from known examples is a tiny form of fitting.

The training rows are `(2, No), (3, No), (4, Yes), (5, No)`. Use these rows to choose a rule. Declare the candidates 3, 4 and 5 before counting. If candidates tie, choose the smaller threshold.

For threshold 4 the predictions are No, No, Yes, Yes. The first three agree with the labels. Start at zero, add one for the first row, one for the second and one for the third. The fourth adds zero. The result is three correct out of four.

| Threshold | Correct training guesses |
|---:|---:|
| 3 | 2 out of 4 |
| 4 | 3 out of 4 |
| 5 | 2 out of 4 |

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Use labeled examples to choose a rule only when the correct decision boundary has not already been specified.

<a id="lesson-32-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 32.3.2 / Steps 4–5 · Work it out · Distinguish using a given rule from learning a rule from examples</strong></p>

<a id="lesson-32-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Thresholds 3, 4 and 5 give 2, 3 and 2 correct training guesses out of 4.](../../assets/figures/32-getting-started-from-zero/figures/training.png)

Read the three threshold labels from top to bottom. The middle bar, threshold 4, shows three correct predictions out of four. Each other threshold gives two correct predictions.

<a id="lesson-32-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If someone hands you the cutoff, you can act without training examples. Use this case to distinguish using a given rule from learning a rule from examples.

**Worked reasoning.** If you compare cutoffs against past labeled cases, those examples help choose the rule.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training_rows</code> | <code>[[2, False], [3, False], [4, True], [5, False]]</code> |
| Line 2 · <code>correct</code> | <code>0</code> |
| Terminal · final line | <code>3</code> |

</details>

**Run the miniature calculation.**

```python
training_rows = [(2, False), (3, False), (4, True), (5, False)]
correct = 0
for items, was_late in training_rows:
    prediction = items >= 4
    if prediction == was_late:
        correct = correct + 1
print(correct)
```

Expected output

```text
3
```

Save as `examples/count_training.py` and run `python examples/count_training.py`. Expected output is `3`. `True` represents Yes and `False` represents No. Each pair groups a count and a known outcome. `for` takes pairs one at a time. Two names receive those two values. The `if` line is inside the loop and the count update is inside the decision, shown by eight spaces. The final print starts at the left edge, so it runs after the loop. Add `print(items, prediction, correct)` inside the loop after the decision to inspect the running count.

Run the [full candidate search](../../examples/first_fitted_rule.py) using `python examples/first_fitted_rule.py`. The outer loop tries thresholds in ascending order. `best_correct` starts at -1, a number below zero, so any real count can replace it. The comparison `>` means strictly larger. It preserves the earlier, smaller threshold when counts tie. The output is as follows.

```text
3 2
4 3
5 2
Chosen threshold: 4
Evaluation correct: 2 of 3
```

Freeze threshold 4 before opening the separate evaluation rows `(2, No), (5, No), (6, Yes)`. The predictions are No, Yes, Yes. Two agree. Five items produces a false alarm. Choosing with the training rows and checking with evaluation rows are two distinct actions. Three evaluation rows provide weak evidence about real deliveries. Changing the rule after this check would require fresh evaluation rows to assess the changed rule.

If all training counts print zero, check that `correct` is reset once per candidate in the full program. If Python reports an unknown name, check its spelling. Use only inputs available before the prediction. Keep later outcomes for checking the guesses.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-32-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 32.3.2 / Steps 6–7 · Model and app · How does a learned rule differ from a constant reference learned from training counts?</strong></p>

<a id="lesson-32-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

In the shared project the choice of a rule comes from earlier labeled examples. A new caller uses the saved choice rather than selecting a fresh rule.

<details markdown="1"><summary>How the saved training procedure works</summary>

A learned rule uses examples to choose its numbers. Compare its final error with a rule that always uses the training fraction.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose email and one earlier contact. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 33.0%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

Compare its final error with a rule that always uses the training fraction.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

</details>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz 32.3.2

<a id="quiz-32-3-2"></a>
For training rows (1, No), (2, No), (3, Yes), (4, Yes), compare thresholds 2, 3 and 4. Freeze the best threshold, then predict the new row with 5 items and observed No. Explain why this row cannot choose the threshold. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

Count correct predictions separately for each candidate.
</details>

[Worked answer](solutions/32-3-2.md) · [Fresh retry](practice/32-3-2.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<a id="lesson-32-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A learned rule uses examples to choose its numbers. Compare its final error with a rule that always uses the training fraction.

**Check your understanding.** How does a learned rule differ from a constant reference learned from training counts?

**Try it.** What makes choosing a cutoff from labeled training examples different from receiving a fixed cutoff in a specification?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-3-2)

**You’re ready to continue when you can distinguish using a given rule from learning a rule from examples** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.4 · Entry Diagnostics and Study Planning](../04-entry-diagnostic/README.md#plan-a-useful-second-attempt). There you will identify the first step of a prediction you cannot yet explain.

<!-- learning-navigation: start 32.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 8 of 10 in this chapter**
> 📍 Course step 501 of 579 · Current lesson 32.3.2
>
> **[Next → 32.4 Plan a useful second attempt](../04-entry-diagnostic/README.md#plan-a-useful-second-attempt)**
>
> [← Previous · 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-3-2)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/training.png)

<!-- learning-navigation: end 32.3.2 bottom -->
