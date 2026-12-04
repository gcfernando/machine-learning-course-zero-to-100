<!-- node-id: 16.6.1; role: section -->
# Publish a versioned stability report
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → [16.6 Limitations and Good Practice](README.md#test-the-limits-before-communicating-an-explanation) → 16.6.1 Test Explanation Stability

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

<!-- unit-reading-map -->

**In this unit**

[1. Publish a versioned stability report](#lesson-16-6-1-part-1) · [2. Publish a versioned stability report](#lesson-16-6-1-part-2) · [3. Which details let someone repeat a stability report after reload?](#lesson-16-6-1-part-3) · [Practice and answers](#lesson-16-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 8 of 8 in this chapter**
> 📍 Course step 305 of 579 · Current lesson 16.6.1
>
> **[Next → 17 Responsible AI: fairness, privacy and security](../../17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security)**
>
> [← Previous · 16.6 Test the limits before communicating an explanation](README.md#test-the-limits-before-communicating-an-explanation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-6-1)

<!-- learning-navigation: end 16.6.1 top -->

</details>

<a id="lesson-16-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 16.6.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-16-6-1-step-1"></a>

## 1. Introduction: build intuition

What should a reviewer be able to reproduce?

Attach the explanation to the exact model version and reference inputs. In the worked program, start with <code>query</code> at <code>[2, 3]</code>. Follow that value to the result in step 5.

<a id="lesson-16-6-1-step-2"></a>

## 2. What it is and why it matters

Keep a model identifier, input schema, output scale, example, background, method/version, random seed, approximation settings and stability evidence. Distinguish variability from changing models and variability from changing explanations of one fixed model.

For the explicit two-feature interaction model, compare point backgrounds (0,0) and (1,1). At input (2,3), the first gives baseline zero and contributions five/three. The second gives baseline two and contributions three/three. Both reconstruct output eight. A report that shows only the larger attribution without naming its background hides an important choice. Use the correlated-tree exercise in 16.6 to inspect seed variation separately.

The versioned JSON output below records both explanations and their additivity residual. For real deployments, include artifact fingerprints and valid held-out records, avoid using future outcomes or sensitive leakage fields in the explanation input, test a changed background and correlated-feature treatment, and communicate the scope in ordinary language. An explanation is a model-behavior statement, while causal effects need a separate design.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-6-1-step-3"></a>

## 3. When and where to use it

Version explanations with their inputs, reference, model and method when users may revisit earlier decisions.

<a id="lesson-16-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 16.6.1 / Steps 4–5 · Publish a versioned stability report</strong></p>

<a id="lesson-16-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Input query — [2,3]. Fitting and representation — Publish a versioned stability report. Checked result — 2 versioned backgrounds; additivity residual 0.](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 16.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[2, 3]</code> |

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-6-1.py) contains

```python
import json
query = [2,3]
f=lambda a,b:a*b+a
reports=[]
for background in [(0,0),(1,1)]:
    x1,x2=query;b1,b2=background
    base=f(b1,b2);prediction=f(x1,x2)
    phi1=.5*((f(x1,b2)-base)+(prediction-f(b1,x2)))
    phi2=.5*((f(b1,x2)-base)+(prediction-f(x1,b2)))
    residual=prediction-base-phi1-phi2
    assert abs(residual)<1e-12
    reports.append(dict(model="interaction-v1",method="two-feature-point-Shapley",input=query,background=background,scale="score points",base=base,contributions=[phi1,phi2],prediction=prediction,residual=residual,interpretation="model behavior; no causal claim"))
print(json.dumps(reports,sort_keys=True))
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/examples/16-6-1.py
```

Expected output

```text
[{"background": [0, 0], "base": 0, "contributions": [5.0, 3.0], "input": [2, 3], "interpretation": "model behavior; no causal claim", "method": "two-feature-point-Shapley", "model": "interaction-v1", "prediction": 8, "residual": 0.0, "scale": "score points"}, {"background": [1, 1], "base": 2, "contributions": [3.0, 3.0], "input": [2, 3], "interpretation": "model behavior; no causal claim", "method": "two-feature-point-Shapley", "model": "interaction-v1", "prediction": 8, "residual": 0.0, "scale": "score points"}]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The two backgrounds describe different reference comparisons. Additivity does not make one causal or universally correct. Keep uncertainty and scope with the report. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-16-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 16.6.1 / Steps 6–7 · Which details let someone repeat a stability report after reload?</strong></p>

<a id="lesson-16-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Attach the explanation to the exact model version and reference inputs. Recheck the numbers when a model artifact changes.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Recheck the numbers when a model artifact changes.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-16-6-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-6-1.md) · [Fresh retry](practice/16-6-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Attach the explanation to the exact model version and reference inputs. Recheck the numbers when a model artifact changes.

**Check your understanding.** Which details let someone repeat a stability report after reload?

**Try it.** Two explanations disagree after a model update. What should be recorded to investigate the change?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-6-1)

**Continue.** [17 · Responsible AI: fairness, privacy and security](../../17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security). A contact recommendation can affect people. Document which decision is made, whose outcomes are visible and who can review a disputed record.

<!-- learning-navigation: start 16.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 8 of 8 in this chapter**
> 📍 Course step 305 of 579 · Current lesson 16.6.1
>
> **[Next → 17 Responsible AI: fairness, privacy and security](../../17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security)**
>
> [← Previous · 16.6 Test the limits before communicating an explanation](README.md#test-the-limits-before-communicating-an-explanation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-6-1)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6-1.png)

<!-- learning-navigation: end 16.6.1 bottom -->
