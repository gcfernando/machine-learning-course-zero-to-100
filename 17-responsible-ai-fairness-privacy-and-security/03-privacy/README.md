<!-- node-id: 17.3; role: topic -->
# State the privacy mechanism and threat model

**By the end of this unit, you can identify what must be accounted for across repeated releases of protected statistics.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → 17.3 Privacy

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17 · Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) introduces how to identify who can review, correct and communicate a disputed contact decision.

**Before you start.** A policy specifies an action. Accountability means that someone is assigned to examine that action and can respond when it is disputed. [Revisit 5.1 · Problem Definition](../../05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model).

<!-- unit-reading-map -->

**In this unit**

[1. State the privacy mechanism and threat model](#lesson-17-3-part-1) · [2. Work it out · Identify what must be accounted for across repeated releases of protected statistics](#lesson-17-3-part-2) · [3. Model and app · Does omitting the customer ID from a request prove anonymity?](#lesson-17-3-part-3) · [Practice and answers](#lesson-17-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 9 of 11 in this chapter**
> 📍 Course step 314 of 579 · Current lesson 17.3
>
> **[Next → 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)**
>
> [← Previous · 17.2.5 Combine fairness evidence with recourse](../02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-3)

<!-- learning-navigation: end 17.3 top -->

</details>

<a id="lesson-17-3-part-1"></a>

<p class="lesson-band"><strong>Topic 17.3 / Steps 1–3 · State the privacy mechanism and threat model</strong></p>

<a id="lesson-17-3-step-1"></a>

## 1. Introduction: build intuition

Publishing a second noisy count is another release. Could an output reveal a training participant?

A customer ID is needed to keep training groups disjoint.

<a id="lesson-17-3-step-2"></a>

## 2. What it is and why it matters

Membership inference asks whether a person participated. Model inversion attempts to infer sensitive input or training-data information. Model extraction attempts to copy a model or approximate its predictive behavior; an extracted model can then support additional attacks. Pseudonyms and synthetic records can still leak or allow reidentification. K-anonymity groups quasi-identifiers but does not by itself protect every sensitive inference.

Differential privacy bounds changes in output distributions between neighboring datasets. The definition needs adjacency,epsilon,and delta where applicable, plus composition accounting. In binary randomized response,report the true bit with probability .75 and the other bit with .25. The largest likelihood ratio is three, giving epsilon log3 for one report. DP-SGD clips per-example gradients and adds calibrated noise with an accountant. Federated learning needs additional protection for client updates. Secure aggregation,homomorphic encryption and multiparty computation address distinct visibility threats. Unlearning requires evidence about removal,not just deleting a raw row.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use operational records to review actual decisions. A numerical score alone cannot resolve a complaint or establish fairness.

State the privacy mechanism, unit of protection and release assumptions before quoting a numerical guarantee.

<a id="lesson-17-3-part-2"></a>

<p class="lesson-band"><strong>Topic 17.3 / Steps 4–5 · Work it out · Identify what must be accounted for across repeated releases of protected statistics</strong></p>

<a id="lesson-17-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Truthful probability.75. Opposite probability.25. Likelihood ratio3. One-release epsilon log3.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/03-privacy/figures/17.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Publishing a second noisy count is another release. Use this case to identify what must be accounted for across repeated releases of protected statistics.

**Worked reasoning.** Track the mechanism, privacy assumptions and cumulative privacy accounting, even if raw rows never appear.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>truthful_probability</code> | <code>0.75</code> |
| Line 3 · <code>ratio</code> | <code>3</code> |
| Line 4 · <code>epsilon</code> | <code>1.09861</code> |
| Terminal · final line | <code>two independent releases basic bound 2.197225</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.3.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/03-privacy/examples/17.3.py`.

```python
import math
truthful_probability = .75
ratio = truthful_probability/(1-truthful_probability)
epsilon = math.log(ratio)
print(ratio, round(epsilon,6))
print("two independent releases basic bound",round(2*epsilon,6))
```

Expected output

```text
3.0 1.098612
two independent releases basic bound 2.197225
```

**Read the result.** A likelihood ratio of three gives a log ratio of about 1.099. Under the exercise’s basic composition rule two releases give a bound of about 2.197. The unit of accounting is a release.

**Pseudonymization.** Replacing a name with a stable customer ID still allows records to be linked. Keep the identity mapping separately and limit access. A dataset containing rare identifying attributes may remain identifiable.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-17-3-part-3"></a>

<p class="lesson-band"><strong>Topic 17.3 / Steps 6–7 · Model and app · Does omitting the customer ID from a request prove anonymity?</strong></p>

<a id="lesson-17-3-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A customer ID is needed to keep training groups disjoint. Excluding it from the request limits disclosure but does not prove anonymity.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Excluding it from the request limits disclosure but does not prove anonymity.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-17-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use truthful probability two thirds. Compute epsilon and explain how repeated reports affect the bound. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.3.md) · [Fresh retry](practice/17.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections



[MITRE threat distinctions](https://github.com/mitre/advmlthreatmatrix/blob/master/pages/adversarial-ml-101.md) support the separate membership, inversion and extraction questions used in this lesson.

<a id="lesson-17-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A customer ID is needed to keep training groups disjoint. Excluding it from the request limits disclosure but does not prove anonymity.

**Check your understanding.** Does omitting the customer ID from a request prove anonymity?

**Try it.** A report publishes aggregate call counts twice under a privacy mechanism. What should be tracked across the two releases?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-3)

**You’re ready to continue when you can identify what must be accounted for across repeated releases of protected statistics** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.4 · Security of ML Systems](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary). There you will decide how a service should handle a model that fails its integrity check.

<!-- learning-navigation: start 17.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 9 of 11 in this chapter**
> 📍 Course step 314 of 579 · Current lesson 17.3
>
> **[Next → 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)**
>
> [← Previous · 17.2.5 Combine fairness evidence with recourse](../02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-3)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/03-privacy/figures/17.3.png)

<!-- learning-navigation: end 17.3 bottom -->
