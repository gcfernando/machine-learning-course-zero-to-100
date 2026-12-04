<!-- node-id: 16.1; role: topic -->
# State what an explanation is allowed to explain

**By the end of this unit, you can explain a contact recommendation by tracing both the score and the policy.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.1 Foundations

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. State what an explanation is allowed to explain](#lesson-16-1-part-1) · [2. Work it out · Explain a contact recommendation by tracing both the score and the policy](#lesson-16-1-part-2) · [3. Model and app · How do a probability explanation and an action explanation differ?](#lesson-16-1-part-3) · [Practice and answers](#lesson-16-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 2 of 8 in this chapter**
> 📍 Course step 299 of 579 · Current lesson 16.1
>
> **[Next → 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)**
>
> [← Previous · 16 Interpretability and explainable AI](../README.md#interpretability-and-explainable-ai)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-1)

<!-- learning-navigation: end 16.1 top -->

</details>

<a id="lesson-16-1-part-1"></a>

<p class="lesson-band"><strong>Topic 16.1 / Steps 1–3 · State what an explanation is allowed to explain</strong></p>

<a id="lesson-16-1-step-1"></a>

## 1. Introduction: build intuition

A score of 0.3 can yield contact under one cutoff and skip under another. Why did the model assign a score to this order?

Explaining the probability and explaining the cutoff decision are different jobs.

<a id="lesson-16-1-step-2"></a>

## 2. What it is and why it matters

An explanation should name the model, output, input representation and scope. Intrinsically interpretable models expose their calculation directly, such as a small rule list or linear sum. A post-hoc method inspects an already fitted system through perturbations, gradients or an approximate surrogate. Interpretability and explainability have overlapping definitions; the practical question is what a user can reliably understand and verify.

A global explanation describes a model across a population. A local explanation describes one prediction. Model-specific methods exploit structure, such as tree paths; model-agnostic methods use the prediction interface. Explanations can help debug data leakage, assess behavior, communicate limits or investigate a scientific hypothesis. The explanation itself is not evidence that the prediction is correct or that a feature causes an outcome.

The declared score here is one point plus two points per item plus three for express service. An order with two items and express service gets one plus four plus three, or eight points. This is a fixed illustrative score, not a calibrated probability. Its local contributions are directly inspectable. The same coefficient formula gives a global description over its declared input domain.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Choose whether the explanation is for a score, probability, decision or historical outcome before generating it.

<a id="lesson-16-1-part-2"></a>

<p class="lesson-band"><strong>Topic 16.1 / Steps 4–5 · Work it out · Explain a contact recommendation by tracing both the score and the policy</strong></p>

<a id="lesson-16-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Input query — (2,1). Fitting and representation — State what an explanation is allowed to explain. Checked result — 8.](../../assets/figures/16-interpretability-and-explainable-ai-xai/01-foundations/figures/16-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A score of 0.3 can yield contact under one cutoff and skip under another. Use this case to explain a contact recommendation by tracing both the score and the policy.

**Worked reasoning.** To explain the action, record the score and the cutoff applied.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>[2, 1]</code> |
| Line 2 · <code>items</code> | <code>2</code> |
| Line 3 · <code>contributions</code> | <code>[1, 4, 3]</code> |
| Terminal · final line | <code>8</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-1.py) contains

```python
query = (2,1)
items,express=query
contributions=[1,2*items,3*express]
print(contributions)
print(sum(contributions))
assert express in [0,1]
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/01-foundations/examples/16-1.py
```

Expected output

```text
[1, 4, 3]
8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

These are score points under a declared rule. The arithmetic explains the model output and does not establish a causal effect of changing service. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-16-1-part-3"></a>

<p class="lesson-band"><strong>Topic 16.1 / Steps 6–7 · Model and app · How do a probability explanation and an action explanation differ?</strong></p>

<a id="lesson-16-1-step-6"></a>

## 6. Show how to apply the concept to a model

Explaining the probability and explaining the cutoff decision are different jobs. Identify which result the user asked about.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Identify which result the user asked about.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-16-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (3,0)`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-1.md) · [Fresh retry](practice/16-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Explaining the probability and explaining the cutoff decision are different jobs. Identify which result the user asked about.

**Check your understanding.** How do a probability explanation and an action explanation differ?

**Try it.** A learner asks why the browser says contact. Which two components should an explanation name?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-1)

**You’re ready to continue when you can explain a contact recommendation by tracing both the score and the policy** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.2 · Intrinsically Interpretable Models](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted). There you will translate a coefficient’s input unit back into a real measurement.

<!-- learning-navigation: start 16.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 2 of 8 in this chapter**
> 📍 Course step 299 of 579 · Current lesson 16.1
>
> **[Next → 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)**
>
> [← Previous · 16 Interpretability and explainable AI](../README.md#interpretability-and-explainable-ai)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-1)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/01-foundations/figures/16-1.png)

<!-- learning-navigation: end 16.1 bottom -->
