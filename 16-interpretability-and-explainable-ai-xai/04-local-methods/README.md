<!-- node-id: 16.4; role: topic -->
# Compute a local attribution and its baseline

**By the end of this unit, you can explain why the reference input matters to a local explanation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.4 Local Explanation Methods

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Compute a local attribution and its baseline](#lesson-16-4-part-1) · [2. Work it out · Explain why the reference input matters to a local explanation](#lesson-16-4-part-2) · [3. Model and app · Which reference do you need to interpret a local score difference?](#lesson-16-4-part-3) · [Practice and answers](#lesson-16-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 5 of 8 in this chapter**
> 📍 Course step 302 of 579 · Current lesson 16.4
>
> **[Next → 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)**
>
> [← Previous · 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-4)

<!-- learning-navigation: end 16.4 top -->

</details>

<a id="lesson-16-4-part-1"></a>

<p class="lesson-band"><strong>Topic 16.4 / Steps 1–3 · Compute a local attribution and its baseline</strong></p>

<a id="lesson-16-4-step-1"></a>

## 1. Introduction: build intuition

A prediction is 0.4. Which reference makes a contribution meaningful?

A local explanation needs a reference request and output scale.

<a id="lesson-16-4-step-2"></a>

## 2. What it is and why it matters

SHAP assigns additive feature attributions using a specified value function/background. For two inputs, average each feature’s marginal contribution across both possible feature-entry orders. With fixed background (0,0), model f(x1,x2)=x1*x2+x1, and input (2,3), the baseline output is zero. Entering x1 first adds two, while entering it after x2 adds eight. Its attribution is five. The second feature receives three. They add to the output difference of eight.

This explicit two-feature Shapley calculation uses a point background and independent missing-feature substitution. Real SHAP implementations choose backgrounds and dependence assumptions. TreeSHAP exploits tree structure, KernelSHAP approximates a weighted coalition problem and DeepSHAP uses network-specific approximations. Summary plots aggregate attributions, dependence plots inspect values and waterfall plots add local contributions to a baseline. Changing the background can change the answer.

LIME fits a local surrogate to weighted perturbations and needs neighborhood/fidelity checks. ICE plots show one instance’s response as one input changes. Counterfactual explanations search for a different model outcome under feasible changes; immutable fields and causal feasibility matter. Anchors are rules intended to stabilize local predictions under a perturbation distribution. These explain model behavior, and must be checked before being presented as actionable changes.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Use a local attribution for one decision and specify its comparison point.

<a id="lesson-16-4-part-2"></a>

<p class="lesson-band"><strong>Topic 16.4 / Steps 4–5 · Work it out · Explain why the reference input matters to a local explanation</strong></p>

<a id="lesson-16-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Input query — [2,3]. Fitting and representation — Compute a local attribution and its baseline. Checked result — 0 5.0 3.0 8.](../../assets/figures/16-interpretability-and-explainable-ai-xai/04-local-methods/figures/16-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A prediction is 0.4. Use this case to explain why the reference input matters to a local explanation.

**Worked reasoning.** Relative to 0.1 its difference is 0.3; relative to 0.3 it is 0.1. State the baseline before comparing contributions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>[2, 3]</code> |
| Line 2 · <code>x1</code> | <code>2</code> |
| Line 6 · <code>phi2</code> | <code>3</code> |
| Terminal · final line | <code>0 5.0 3.0 8</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-4.py) contains

```python
query = [2,3]
x1,x2=query
f=lambda a,b:a*b+a
baseline=f(0,0)
phi1=.5*((f(x1,0)-baseline)+(f(x1,x2)-f(0,x2)))
phi2=.5*((f(0,x2)-baseline)+(f(x1,x2)-f(x1,0)))
print(baseline,phi1,phi2,f(x1,x2))
assert abs(baseline+phi1+phi2-f(x1,x2))<1e-12
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/04-local-methods/examples/16-4.py
```

Expected output

```text
0 5.0 3.0 8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Additivity verifies the chosen model/value-function calculation. It does not settle the correct background or causal interpretation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-16-4-part-3"></a>

<p class="lesson-band"><strong>Topic 16.4 / Steps 6–7 · Model and app · Which reference do you need to interpret a local score difference?</strong></p>

<a id="lesson-16-4-step-6"></a>

## 6. Show how to apply the concept to a model

A local explanation needs a reference request and output scale. A difference in probability points is distinct from a change in log odds.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A difference in probability points is distinct from a change in log odds.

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

<a id="quiz-16-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-4.md) · [Fresh retry](practice/16-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A local explanation needs a reference request and output scale. A difference in probability points is distinct from a change in log odds.

**Check your understanding.** Which reference do you need to interpret a local score difference?

**Try it.** Two explanations assign different contributions to the same call because their reference inputs differ. What should be reported?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-4)

**You’re ready to continue when you can explain why the reference input matters to a local explanation** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.5 · Deep Learning Interpretability](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference). There you will check whether additive contributions account for the difference from a baseline.

<!-- learning-navigation: start 16.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 5 of 8 in this chapter**
> 📍 Course step 302 of 579 · Current lesson 16.4
>
> **[Next → 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)**
>
> [← Previous · 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-4)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/04-local-methods/figures/16-4.png)

<!-- learning-navigation: end 16.4 bottom -->
