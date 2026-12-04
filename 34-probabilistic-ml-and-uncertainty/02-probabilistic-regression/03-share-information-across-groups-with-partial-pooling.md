<!-- node-id: 34.2.3; role: section -->
# Share Information Across Groups With Partial Pooling

**By the end of this unit, you can explain why a small group’s estimate can borrow information from other groups.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.2 Probabilistic Regression](README.md#probabilistic-regression) → 34.2.3 Share Information Across Groups With Partial Pooling

**Build on the parent lesson.** [34.2 · Probabilistic Regression](README.md#probabilistic-regression) introduces how to describe what a predictive distribution adds to a mean prediction.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Share Information Across Groups With Partial Pooling](#lesson-34-2-3-part-1) · [2. Work it out · Explain why a small group’s estimate can borrow information from other groups](#lesson-34-2-3-part-2) · [3. Model and app · What would partial pooling do to a small channel group's separate estimate?](#lesson-34-2-3-part-3) · [Practice and answers](#lesson-34-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 7 of 13 in this chapter**
> 📍 Course step 523 of 579 · Current lesson 34.2.3
>
> **[Next → 34.3 Probabilistic Graphical Models](../03-probabilistic-graphical-models/README.md#probabilistic-graphical-models)**
>
> [← Previous · 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-3)

<!-- learning-navigation: end 34.2.3 top -->

</details>

<a id="lesson-34-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 34.2.3 / Steps 1–3 · Share Information Across Groups With Partial Pooling</strong></p>

<a id="lesson-34-2-3-step-1"></a>

## 1. Introduction: build intuition

One positive in a group of one gives a raw fraction of 100%. How far should a two-observation store move toward the group mean?

Partial pooling can move small-group estimates toward a shared mean.

<a id="lesson-34-2-3-step-2"></a>

## 2. What it is and why it matters

For a normal model with observation variance four, shared mean ten and group-mean prior variance one, four prior-equivalent observations pull the separate mean toward ten. An observed mean of sixteen with two measurements therefore gives (2×16 + 4×10)/6 = 12.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Use partial pooling when related groups have unequal amounts of evidence and a shared population model is defensible.

<a id="lesson-34-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 34.2.3 / Steps 4–5 · Work it out · Explain why a small group’s estimate can borrow information from other groups</strong></p>

<a id="lesson-34-2-3-step-4"></a>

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

![count = 2 gives 12.0.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-3.png)

Follow the input into the calculation. An unseen store uses the group prior. Compare seen and new groups separately in the accompanying lab.

<a id="lesson-34-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One positive in a group of one gives a raw fraction of 100%. Use this case to explain why a small group’s estimate can borrow information from other groups.

**Worked reasoning.** A partially pooled estimate also uses evidence about other groups, reducing dependence on this single outcome.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>count</code> | <code>2</code> |
| Terminal · final line | <code>12.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-3.py`. [Open the script](examples/34-2-3.py).

```python
count = 2
print(round((count*16+4*10)/(count+4),2))
```

Expected output

```text
12.0
```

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

<a id="lesson-34-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 34.2.3 / Steps 6–7 · Model and app · What would partial pooling do to a small channel group&#x27;s separate estimate?</strong></p>

<a id="lesson-34-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Partial pooling can move small-group estimates toward a shared mean. Start by inspecting the raw channel-specific counts and denominators.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Start by inspecting the raw channel-specific counts and denominators.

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

<a id="quiz-34-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `count` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-3.md) · [Fresh retry](practice/34-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Partial pooling can move small-group estimates toward a shared mean. Start by inspecting the raw channel-specific counts and denominators.

**Check your understanding.** What would partial pooling do to a small channel group's separate estimate?

**Try it.** A tiny channel group has one positive in one call. How might partial pooling differ from reporting a standalone rate of 100%?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-2-3)

**You’re ready to continue when you can explain why a small group’s estimate can borrow information from other groups** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.3 · Probabilistic Graphical Models](../03-probabilistic-graphical-models/README.md#probabilistic-graphical-models). There you will distinguish a graphical probability model from evidence of causation.

<!-- learning-navigation: start 34.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 7 of 13 in this chapter**
> 📍 Course step 523 of 579 · Current lesson 34.2.3
>
> **[Next → 34.3 Probabilistic Graphical Models](../03-probabilistic-graphical-models/README.md#probabilistic-graphical-models)**
>
> [← Previous · 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-3)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-3.png)

<!-- learning-navigation: end 34.2.3 bottom -->
