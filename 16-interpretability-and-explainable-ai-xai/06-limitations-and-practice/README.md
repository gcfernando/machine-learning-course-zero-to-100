<!-- node-id: 16.6; role: topic -->
# Test the limits before communicating an explanation

**By the end of this unit, you can check whether a suggested change is feasible for the person receiving it.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.6 Limitations and Good Practice

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 16.6.1 | Section | [Publish a versioned stability report](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report) |

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Test the limits before communicating an explanation](#lesson-16-6-part-1) · [2. Work it out · Check whether a suggested change is feasible for the person receiving it](#lesson-16-6-part-2) · [3. Model and app · Can identical model explanations explain two different observed outcomes?](#lesson-16-6-part-3) · [Practice and answers](#lesson-16-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 7 of 8 in this chapter**
> 📍 Course step 304 of 579 · Current lesson 16.6
>
> **[Next → 16.6.1 Publish a versioned stability report](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)**
>
> [← Previous · 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-6)

<!-- learning-navigation: end 16.6 top -->

</details>

<a id="lesson-16-6-part-1"></a>

<p class="lesson-band"><strong>Topic 16.6 / Steps 1–3 · Test the limits before communicating an explanation</strong></p>

<a id="lesson-16-6-step-1"></a>

## 1. Introduction: build intuition

A caller cannot travel backward to erase a real prior call. Can two accurate models disagree about importance?

Identical requests receive identical model explanations despite different eventual outcomes.

<a id="lesson-16-6-step-2"></a>

## 2. What it is and why it matters

If two inputs are perfect copies, either can carry the same predictive information. A tree may choose one as its first split depending on its seed. A coefficient model may divide weight between them. Shuffling one copy can produce combinations never observed in the real population. Reporting one feature as the unique cause of the outcome would exceed that evidence.

Explanations can vary with sample, seed, background, correlation assumptions and approximation settings. They can also be manipulated by a model that behaves differently on the explainer’s synthetic neighborhood. Explanations describe a selected fitted system and output, so data leakage in the model can be faithfully explained while the model remains invalid. Check the original prediction workflow first.

SHAP, LIME, InterpretML, Captum, Alibi and sklearn.inspection provide different interfaces and assumptions. Choose tools for the explanation question, publish model/version/background details and assess fidelity and stability. A regulator- or user-facing account also needs the decision context, permitted actions and relevant rights; this technical lesson does not establish jurisdiction-specific compliance.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Test feasibility and sensitivity before presenting counterfactual changes as actionable advice.

<a id="lesson-16-6-part-2"></a>

<p class="lesson-band"><strong>Topic 16.6 / Steps 4–5 · Work it out · Check whether a suggested change is feasible for the person receiving it</strong></p>

<a id="lesson-16-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![Input query — [2,2]. Fitting and representation — Test the limits before communicating an explanation. Checked result — 3 model seeds; copied features can share predictive information.](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A caller cannot travel backward to erase a real prior call. Use this case to check whether a suggested change is feasible for the person receiving it.

**Worked reasoning.** A model sensitivity check can vary that field, but an actionable recommendation needs a feasible change.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[2, 2]</code> |
| Line 3 · <code>X</code> | <code>[[0, 0], [1, 1], [2, 2], [3, 3]]</code> |
| Line 3 · <code>y</code> | <code>[0, 2, 4, 6]</code> |
| Terminal · final line | <code>2 [1.0, 0.0] [5.0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-6.py) contains

```python
from sklearn.tree import DecisionTreeRegressor
query = [2,2]
X=[[0,0],[1,1],[2,2],[3,3]];y=[0,2,4,6]
for seed in [0,1,2]:
    model=DecisionTreeRegressor(max_depth=1,random_state=seed).fit(X,y)
    print(seed,model.feature_importances_.tolist(),model.predict([query]).tolist())
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/examples/16-6.py
```

Expected output

```text
0 [0.0, 1.0] [5.0]
1 [0.0, 1.0] [5.0]
2 [1.0, 0.0] [5.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Equal predictive information in copied features can give different individual importance allocations. This supports a correlation/stability caveat, not a causal ranking. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-16-6-part-3"></a>

<p class="lesson-band"><strong>Topic 16.6 / Steps 6–7 · Model and app · Can identical model explanations explain two different observed outcomes?</strong></p>

<a id="lesson-16-6-step-6"></a>

## 6. Show how to apply the concept to a model

Identical requests receive identical model explanations despite different eventual outcomes. Feature attribution cannot explain an individual's actual decision.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Feature attribution cannot explain an individual's actual decision.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-16-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [1,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-6.md) · [Fresh retry](practice/16-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [16.6.1 — Publish a versioned stability report](01-publish-a-versioned-stability-report.md)

<a id="lesson-16-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Identical requests receive identical model explanations despite different eventual outcomes. Feature attribution cannot explain an individual's actual decision.

**Check your understanding.** Can identical model explanations explain two different observed outcomes?

**Try it.** A suggested counterfactual reduces a caller’s historical contact count. Why might it be a poor action recommendation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-6)

**You’re ready to continue when you can check whether a suggested change is feasible for the person receiving it** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.6.1 · Test Explanation Stability](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report). There you will investigate a change in explanations while holding the comparison conditions fixed.

<!-- learning-navigation: start 16.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 7 of 8 in this chapter**
> 📍 Course step 304 of 579 · Current lesson 16.6
>
> **[Next → 16.6.1 Publish a versioned stability report](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)**
>
> [← Previous · 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-6)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6.png)

<!-- learning-navigation: end 16.6 bottom -->
