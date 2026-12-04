<!-- node-id: 17.2.3; role: section -->
# Mitigate a stated harm and verify side effects

**By the end of this unit, you can evaluate the benefit and cost of a proposed fairness intervention.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → [17.2 Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) → 17.2.3 Mitigation Strategies

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17.2 · Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) introduces how to define the group, outcome and denominator before interpreting a fairness difference.

**Before you start.** A selection rate divides selected people or cases by the eligible people or cases in a group. A true-positive rate uses only actual positives. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Mitigate a stated harm and verify side effects](#lesson-17-2-3-part-1) · [2. Work it out · Evaluate the benefit and cost of a proposed fairness intervention](#lesson-17-2-3-part-2) · [3. Model and app · What trade-off can lowering or raising the contact cutoff create?](#lesson-17-2-3-part-3) · [Practice and answers](#lesson-17-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 6 of 11 in this chapter**
> 📍 Course step 311 of 579 · Current lesson 17.2.3
>
> **[Next → 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)**
>
> [← Previous · 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-3)

<!-- learning-navigation: end 17.2.3 top -->

</details>

<a id="lesson-17-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 17.2.3 / Steps 1–3 · Mitigate a stated harm and verify side effects</strong></p>

<a id="lesson-17-2-3-step-1"></a>

## 1. Introduction: build intuition

If lowering a threshold increases both desired contacts and unwanted calls, record both changes by group. Would changing a threshold reduce a particular harm?

A different threshold can reduce some unwanted contacts while missing subscribers.

<a id="lesson-17-2-3-step-2"></a>

## 2. What it is and why it matters

Preprocessing can reweight examples or change acquisition coverage. In-processing can constrain an optimization or discourage prediction of group membership. Postprocessing can change thresholds or route uncertain cases to review. Each intervention changes some decisions and can affect utility,calibration and other groups.

Removing proxies is difficult because many retained fields can encode similar information. Group-specific thresholds involve legal and operational questions as well as statistical trade-offs. Fairlearn and AIF360 provide assessment/mitigation tools, while the purpose and policy must be justified by the project. Compare candidates on development and report final effects under the frozen rule.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Declare the group and the decision before comparing rates. Different denominators answer different fairness questions.

Evaluate mitigation against its stated harm and monitor costs shifted to other groups or decisions.

<a id="lesson-17-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 17.2.3 / Steps 4–5 · Work it out · Evaluate the benefit and cost of a proposed fairness intervention</strong></p>

<a id="lesson-17-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Scores.2,.45,.6,.8. Threshold.5 ->2 selected. Threshold.4 ->3 selected. Evaluate harms and capacity.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If lowering a threshold increases both desired contacts and unwanted calls, record both changes by group. Use this case to evaluate the benefit and cost of a proposed fairness intervention.

**Worked reasoning.** A smaller gap in one measure does not describe the whole intervention.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>scores</code> | <code>[0.2, 0.45, 0.6, 0.8]</code> |
| Terminal · final line | <code>0.4 [0, 1, 1, 1] 3</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.3.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.3.py`.

```python
scores = [.2,.45,.6,.8]
for threshold in [.5,.4]:
    decisions = [int(score>=threshold) for score in scores]
    print(threshold,decisions,sum(decisions))
```

Expected output

```text
0.5 [0, 0, 1, 1] 2
0.4 [0, 1, 1, 1] 3
```

**Read the result.** Lowering the cutoff from 0.5 to 0.4 changes one decision and raises selections from two to three. Inspect who gains, who bears the workload and which outcomes are known.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-17-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 17.2.3 / Steps 6–7 · Model and app · What trade-off can lowering or raising the contact cutoff create?</strong></p>

<a id="lesson-17-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

A different threshold can reduce some unwanted contacts while missing subscribers. Recount benefits and costs for each affected group.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Recount benefits and costs for each affected group.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-17-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use threshold .7. Which decisions change relative to .5? Which labels are needed to judge benefit? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.3.md) · [Fresh retry](practice/17.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-17-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A different threshold can reduce some unwanted contacts while missing subscribers. Recount benefits and costs for each affected group.

**Check your understanding.** What trade-off can lowering or raising the contact cutoff create?

**Try it.** A policy change reduces a selection-rate gap but doubles the number of unwanted contacts. What would a mitigation review report?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-2-3)

**You’re ready to continue when you can evaluate the benefit and cost of a proposed fairness intervention** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.2.4 · Fairness Auditing](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty). There you will report group support alongside an observed fairness rate.

<!-- learning-navigation: start 17.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 6 of 11 in this chapter**
> 📍 Course step 311 of 579 · Current lesson 17.2.3
>
> **[Next → 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)**
>
> [← Previous · 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-3)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.3.png)

<!-- learning-navigation: end 17.2.3 bottom -->
