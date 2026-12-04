<!-- node-id: 9.3.6; role: section -->
# Weight evaluation for the intended population

**By the end of this unit, you can choose whether an evaluation average gives equal weight to calls or customers.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.3 Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) → 9.3.6 Use an Evaluation Sample That Represents the Intended Population

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.3 · Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) introduces how to trace which customers are fitted and which are held out in one validation round.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Weight evaluation for the intended population](#lesson-9-3-6-part-1) · [2. Work it out · Choose whether an evaluation average gives equal weight to calls or customers](#lesson-9-3-6-part-2) · [3. Model and app · Why do equal customer weights match equal call weights in this particular training fixture?](#lesson-9-3-6-part-3) · [Practice and answers](#lesson-9-3-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 12 of 17 in this chapter**
> 📍 Course step 178 of 579 · Current lesson 9.3.6
>
> **[Next → 9.4 Recognize an unfair look at the answer](../04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer)**
>
> [← Previous · 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-6)

<!-- learning-navigation: end 9.3.6 top -->

</details>

<a id="lesson-9-3-6-part-1"></a>

<p class="lesson-band"><strong>Section 9.3.6 / Steps 1–3 · Weight evaluation for the intended population</strong></p>

<a id="lesson-9-3-6-step-1"></a>

## 1. Introduction: build intuition

One person has four calls and another has one. Which denominator describes deployment?

Match per-call or per-person weighting to the population the reported number describes.

<a id="lesson-9-3-6-step-2"></a>

## 2. What it is and why it matters

A deliberately balanced sample has five group-A and five group-B cases. A has one error and B three. The raw sample rate is four out of ten, or40%. If deployment is90% A and10% B, combine the within-group rates: .9 times .2 plus .1 times .6 equals .24. This requires representative sampling within groups and a justified target mix.

Training weights alter a fitting objective; evaluation weights estimate a target-population result. They serve different jobs. The normalized weighted denominator below is one, with contributions .9 and .1. Ten observations give little precision, especially within groups. Weights cannot create evidence for absent subgroups or correct unknown selection within a group.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-3-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Choose per-call or per-customer weighting according to whose experience the metric should represent.

<a id="lesson-9-3-6-part-2"></a>

<p class="lesson-band"><strong>Section 9.3.6 / Steps 4–5 · Work it out · Choose whether an evaluation average gives equal weight to calls or customers</strong></p>

<a id="lesson-9-3-6-step-4"></a>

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

![A error1/5 =20%. B error3/5 =60%. Target mix90% A,10% B. Weighted error24%; raw40%.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-3-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One person has four calls and another has one. Use this case to choose whether an evaluation average gives equal weight to calls or customers.

**Worked reasoning.** Averaging all five gives the first person four times the contribution. Average within each person first to give each person equal weight.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.3.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>[1, 3]</code> |
| Line 2 · <code>counts</code> | <code>[5, 5]</code> |
| Line 4 · <code>rates</code> | <code>[0.2, 0.6]</code> |
| Terminal · final line | <code>population 0.24</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.6.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.6.py`.

```python
errors = [1,3]
counts = [5,5]
mix = [.9,.1]
rates = [e/n for e,n in zip(errors,counts)]
print("sample", sum(errors), "/", sum(counts), "=", sum(errors)/sum(counts))
print("group counts", counts, "weighted denominator", sum(mix))
print("population", round(sum(w*r for w,r in zip(mix,rates)), 6))
```

Expected output

```text
sample 4 / 10 = 0.4
group counts [5, 5] weighted denominator 1.0
population 0.24
```

**Read the result.** Four errors among ten sampled rows give 0.4. Reweighting the groups to represent the intended population gives 0.24. Both numbers can describe the same error records.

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

<a id="lesson-9-3-6-part-3"></a>

<p class="lesson-band"><strong>Section 9.3.6 / Steps 6–7 · Model and app · Why do equal customer weights match equal call weights in this particular training fixture?</strong></p>

<a id="lesson-9-3-6-step-6"></a>

## 6. Show how to apply the concept to a model

Each customer has exactly two events. That equivalence fails if call counts differ across people.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-3-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Match per-call or per-person weighting to the population the reported number describes.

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

<a id="quiz-9-3-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use target mix [.75,.25]. Report raw and weighted rates and name the assumption. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.6.md) · [Fresh retry](practice/9.3.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-3-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Match per-call or per-person weighting to the population the reported number describes.

**Check your understanding.** Why do equal customer weights match equal call weights in this particular training fixture?

**Try it.** One customer contributes ten scored calls and another contributes one. How could you give each customer equal influence in evaluation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-3-6)

**You’re ready to continue when you can choose whether an evaluation average gives equal weight to calls or customers** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.4 · Data Leakage](../04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer). There you will trace a suspiciously accurate input back to when and how it was created.

<!-- learning-navigation: start 9.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 12 of 17 in this chapter**
> 📍 Course step 178 of 579 · Current lesson 9.3.6
>
> **[Next → 9.4 Recognize an unfair look at the answer](../04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer)**
>
> [← Previous · 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-6)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.6.png)

<!-- learning-navigation: end 9.3.6 bottom -->
