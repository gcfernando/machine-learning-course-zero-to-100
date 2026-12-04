<!-- node-id: 16.2; role: topic -->
# Read coefficients on the scale they were fitted

**By the end of this unit, you can translate a coefficient’s input unit back into a real measurement.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.2 Intrinsically Interpretable Models

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Read coefficients on the scale they were fitted](#lesson-16-2-part-1) · [2. Work it out · Translate a coefficient’s input unit back into a real measurement](#lesson-16-2-part-2) · [3. Model and app · In what units does the numeric coefficient operate?](#lesson-16-2-part-3) · [Practice and answers](#lesson-16-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 3 of 8 in this chapter**
> 📍 Course step 300 of 579 · Current lesson 16.2
>
> **[Next → 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)**
>
> [← Previous · 16.1 State what an explanation is allowed to explain](../01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-2)

<!-- learning-navigation: end 16.2 top -->

</details>

<a id="lesson-16-2-part-1"></a>

<p class="lesson-band"><strong>Topic 16.2 / Steps 1–3 · Read coefficients on the scale they were fitted</strong></p>

<a id="lesson-16-2-step-1"></a>

## 1. Introduction: build intuition

If one standardized unit represents two raw contacts, increasing the raw count by one changes that feature by one half. What does one coefficient measure?

The numeric coefficient multiplies a standardized count.

<a id="lesson-16-2-step-2"></a>

## 2. What it is and why it matters

A linear coefficient multiplies its input in the fitted representation. If item count was standardized, its coefficient describes a one-training-standard-deviation change while other modeled inputs are held fixed. Original-unit and standardized coefficients have different meanings. Correlated inputs can make individual weights unstable.

Logistic regression models log odds as a linear sum. A coefficient of log(2) multiplies the fitted odds by two for a one-unit feature increase, holding other inputs fixed. Starting log odds zero gives odds one and probability one half. Add log(2) once to get odds two and probability two thirds. This is an association within the model and representation. A probability change depends on its starting value.

Small decision trees and rule lists expose paths or conditions. Generalized Additive Models sum separate feature functions; Explainable Boosting Machines fit flexible additive shapes and selected interactions. Scorecards convert declared contributions into points. Their usefulness depends on size, feature meaning, constraints and validation. A large tree or opaque feature can defeat readability despite the model family’s label.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Interpret a coefficient on the representation and output scale actually fitted.

<a id="lesson-16-2-part-2"></a>

<p class="lesson-band"><strong>Topic 16.2 / Steps 4–5 · Work it out · Translate a coefficient’s input unit back into a real measurement</strong></p>

<a id="lesson-16-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Input query — 1. Fitting and representation — Read coefficients on the scale they were fitted. Checked result — 0.6931 2.0 0.6667.](../../assets/figures/16-interpretability-and-explainable-ai-xai/02-interpretable-models/figures/16-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If one standardized unit represents two raw contacts, increasing the raw count by one changes that feature by one half. Use this case to translate a coefficient’s input unit back into a real measurement.

**Worked reasoning.** Interpret the coefficient on its fitted scale.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>1</code> |
| Line 3 · <code>coefficient</code> | <code>0.693147</code> |
| Line 6 · <code>probability</code> | <code>0.666667</code> |
| Terminal · final line | <code>0.6931 2.0 0.6667</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-2.py) contains

```python
import math
query = 1
coefficient=math.log(2)
log_odds=coefficient*query
odds=math.exp(log_odds)
probability=odds/(1+odds)
print(round(log_odds,4),round(odds,4),round(probability,4))
assert 0<probability<1
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/02-interpretable-models/examples/16-2.py
```

Expected output

```text
0.6931 2.0 0.6667
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

An odds multiplier is not a fixed probability increase. Interpret coefficients with units, preprocessing, reference levels and correlation assumptions. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-16-2-part-3"></a>

<p class="lesson-band"><strong>Topic 16.2 / Steps 6–7 · Model and app · In what units does the numeric coefficient operate?</strong></p>

<a id="lesson-16-2-step-6"></a>

## 6. Show how to apply the concept to a model

The coefficient multiplies a count measured in training standard deviations. One additional raw contact increases that feature by 1/1.653595, about 0.605 standardized units. Relate that change to the model’s score before interpreting probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Convert a one-contact change into training-scale units before interpreting its size.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-16-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 2`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-2.md) · [Fresh retry](practice/16-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The numeric coefficient multiplies a standardized count. Convert a one-contact change into training-scale units before interpreting its size.

**Check your understanding.** In what units does the numeric coefficient operate?

**Try it.** What does a unit change in the standardized-count feature mean in raw contact units?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-2)

**You’re ready to continue when you can translate a coefficient’s input unit back into a real measurement** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.3 · Global Model-Agnostic Methods](../03-global-methods/README.md#ask-what-a-global-perturbation-changes). There you will spot a limitation of a global feature-importance experiment.

<!-- learning-navigation: start 16.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 3 of 8 in this chapter**
> 📍 Course step 300 of 579 · Current lesson 16.2
>
> **[Next → 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)**
>
> [← Previous · 16.1 State what an explanation is allowed to explain](../01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-2)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/02-interpretable-models/figures/16-2.png)

<!-- learning-navigation: end 16.2 bottom -->
