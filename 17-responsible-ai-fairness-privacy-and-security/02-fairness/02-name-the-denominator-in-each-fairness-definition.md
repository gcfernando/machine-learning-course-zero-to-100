<!-- node-id: 17.2.2; role: section -->
# Name the denominator in each fairness definition

**By the end of this unit, you can calculate group-specific rates and state what each denominator represents.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → [17.2 Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) → 17.2.2 Fairness Definitions

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17.2 · Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) introduces how to define the group, outcome and denominator before interpreting a fairness difference.

**Before you start.** A selection rate divides selected people or cases by the eligible people or cases in a group. A true-positive rate uses only actual positives. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Name the denominator in each fairness definition](#lesson-17-2-2-part-1) · [2. Work it out · Calculate group-specific rates and state what each denominator represents](#lesson-17-2-2-part-2) · [3. Model and app · What denominator is implied by 15 out of 48 email calls?](#lesson-17-2-2-part-3) · [Practice and answers](#lesson-17-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 5 of 11 in this chapter**
> 📍 Course step 310 of 579 · Current lesson 17.2.2
>
> **[Next → 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)**
>
> [← Previous · 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-2)

<!-- learning-navigation: end 17.2.2 top -->

</details>

<a id="lesson-17-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 17.2.2 / Steps 1–3 · Name the denominator in each fairness definition</strong></p>

<a id="lesson-17-2-2-step-1"></a>

## 1. Introduction: build intuition

Three contacted positives among five actual positives give a true-positive rate of 3/5. What does equality compare?

Fifteen positives among 48 email calls answers a rate question about email calls.

<a id="lesson-17-2-2-step-2"></a>

## 2. What it is and why it matters

Demographic parity compares selection rates among all group members. Equal opportunity compares true-positive rates among actual positives. Equalized odds compares both true-positive and false-positive rates. Predictive parity compares positive predictive values among selected people. Calibration within groups compares predicted probabilities with frequencies.

Individual fairness requires a justified similarity measure. Counterfactual fairness asks about decisions under changes to a sensitive attribute in a causal model, requiring causal assumptions. These questions differ. With unequal base rates, imperfect predictors generally cannot simultaneously satisfy all familiar calibration and error-rate parity constraints. State the particular conditions and trade-offs rather than promising every criterion at once. Undefined denominators must remain visible.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Declare the group and the decision before comparing rates. Different denominators answer different fairness questions.

Choose a fairness rate by its denominator and the decision error whose burden you want to measure.

<a id="lesson-17-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 17.2.2 / Steps 4–5 · Work it out · Calculate group-specific rates and state what each denominator represents</strong></p>

<a id="lesson-17-2-2-step-4"></a>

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

![TPR denominator actual positive. FPR denominator actual negative. PPV denominator predicted positive. Undefined denominators stay explicit.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Three contacted positives among five actual positives give a true-positive rate of 3/5. Use this case to calculate group-specific rates and state what each denominator represents.

**Worked reasoning.** False-positive rate uses actual negatives as its denominator instead.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>{&#x27;A&#x27;: [3, 1, 1, 3], &#x27;B&#x27;: [1, 1, 3, 3]}</code> |
| Terminal · final line | <code>B TPR 0.25 FPR 0.25 PPV 0.5</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.2.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.2.py`.

```python
counts = {"A": (3,1,1,3), "B": (1,1,3,3)}
for group,(tp,fp,fn,tn) in counts.items():
    print(group,"TPR",tp/(tp+fn),"FPR",fp/(fp+tn),"PPV",tp/(tp+fp))
```

Expected output

```text
A TPR 0.75 FPR 0.25 PPV 0.75
B TPR 0.25 FPR 0.25 PPV 0.5
```

**Read the result.** Both groups have a false-positive rate of 0.25, yet their true-positive rates differ. Each rate starts with a different set of people in its denominator.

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

<a id="lesson-17-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 17.2.2 / Steps 6–7 · Model and app · What denominator is implied by 15 out of 48 email calls?</strong></p>

<a id="lesson-17-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Fifteen positives among 48 email calls answers a rate question about email calls. Changing the denominator changes the fairness question.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Changing the denominator changes the fairness question.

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

<a id="quiz-17-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For B use TP=2,FP=1,FN=2,TN=3. Compute all three rates and name the denominators. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.2.md) · [Fresh retry](practice/17.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-17-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fifteen positives among 48 email calls answers a rate question about email calls. Changing the denominator changes the fairness question.

**Check your understanding.** What denominator is implied by 15 out of 48 email calls?

**Try it.** For four actual subscribers and six nonsubscribers, three subscribers and two nonsubscribers are contacted. Find TPR and FPR.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-2-2)

**You’re ready to continue when you can calculate group-specific rates and state what each denominator represents** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.2.3 · Mitigation Strategies](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects). There you will evaluate the benefit and cost of a proposed fairness intervention.

<!-- learning-navigation: start 17.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 5 of 11 in this chapter**
> 📍 Course step 310 of 579 · Current lesson 17.2.2
>
> **[Next → 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)**
>
> [← Previous · 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-2)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.2.png)

<!-- learning-navigation: end 17.2.2 bottom -->
