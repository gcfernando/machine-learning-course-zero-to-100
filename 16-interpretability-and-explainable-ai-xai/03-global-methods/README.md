<!-- node-id: 16.3; role: topic -->
# Ask what a global perturbation changes

**By the end of this unit, you can spot a limitation of a global feature-importance experiment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.3 Global Model-Agnostic Methods

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Ask what a global perturbation changes](#lesson-16-3-part-1) · [2. Work it out · Spot a limitation of a global feature-importance experiment](#lesson-16-3-part-2) · [3. Model and app · What problem can shuffling channel create in the observed training table?](#lesson-16-3-part-3) · [Practice and answers](#lesson-16-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 4 of 8 in this chapter**
> 📍 Course step 301 of 579 · Current lesson 16.3
>
> **[Next → 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)**
>
> [← Previous · 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-3)

<!-- learning-navigation: end 16.3 top -->

</details>

<a id="lesson-16-3-part-1"></a>

<p class="lesson-band"><strong>Topic 16.3 / Steps 1–3 · Ask what a global perturbation changes</strong></p>

<a id="lesson-16-3-step-1"></a>

## 1. Introduction: build intuition

Shuffle channel independently of count. What does a partial dependence curve average?

Shuffling channel or contact count can create combinations absent from training.

<a id="lesson-16-3-step-2"></a>

## 2. What it is and why it matters

It replaces one feature with a grid value while keeping the other features from the reference rows, then averages model predictions. With model f(x1,x2)=x1+x2 and reference rows (0,0),(1,1),(2,2), fixing x1=3 gives predictions three,four,five and mean four. Several of these synthetic combinations are outside the observed x1=x2 relationship.

Permutation importance shuffles a feature on held-out development data and measures score degradation, as implemented in Chapter 8.5.4. Correlated substitutes can hide reliance or create unrealistic combinations. PDP shares the marginal-replacement problem for correlated inputs. Accumulated Local Effects averages local changes within observed neighborhoods and accumulates them, reducing some extrapolation issues while still relying on a fitted model and binning choices. A global surrogate fits a simpler model to the original model’s predictions and needs a fidelity check; it can omit important behavior.

Always state reference population, output scale, score units and validity of generated combinations. A global model response does not imply a causal intervention in the real process.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Use global perturbations to inspect reliance on a feature, checking whether the perturbations create implausible inputs.

<a id="lesson-16-3-part-2"></a>

<p class="lesson-band"><strong>Topic 16.3 / Steps 4–5 · Work it out · Spot a limitation of a global feature-importance experiment</strong></p>

<a id="lesson-16-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![Input query — 3. Fitting and representation — Ask what a global perturbation changes. Checked result — observed relation x1=x2 False.](../../assets/figures/16-interpretability-and-explainable-ai-xai/03-global-methods/figures/16-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Shuffle channel independently of count. Use this case to spot a limitation of a global feature-importance experiment.

**Worked reasoning.** Some new pairs may be rare or absent in real calls. Report how you shuffled before interpreting a change in error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>3</code> |
| Line 2 · <code>reference</code> | <code>[[0, 0], [1, 1], [2, 2]]</code> |
| Line 3 · <code>predictions</code> | <code>[3, 4, 5]</code> |
| Terminal · final line | <code>observed relation x1=x2 False</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-3.py) contains

```python
query = 3
reference=[(0,0),(1,1),(2,2)]
predictions=[query+x2 for x1,x2 in reference]
print(predictions)
print(sum(predictions)/len(predictions))
print("observed relation x1=x2",all(query==x2 for x1,x2 in reference))
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/03-global-methods/examples/16-3.py
```

Expected output

```text
[3, 4, 5]
4.0
observed relation x1=x2 False
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The PDP mean uses the reference distribution of the other input. It can evaluate combinations absent from the observed data. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-16-3-part-3"></a>

<p class="lesson-band"><strong>Topic 16.3 / Steps 6–7 · Model and app · What problem can shuffling channel create in the observed training table?</strong></p>

<a id="lesson-16-3-step-6"></a>

## 6. Show how to apply the concept to a model

Shuffling channel or contact count can create combinations absent from training. Inspect observed pairs before interpreting global importance.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Inspect observed pairs before interpreting global importance.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-16-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 1`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-3.md) · [Fresh retry](practice/16-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Shuffling channel or contact count can create combinations absent from training. Inspect observed pairs before interpreting global importance.

**Check your understanding.** What problem can shuffling channel create in the observed training table?

**Try it.** Why might shuffling channel values across the whole validation cohort create unrealistic examples?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-3)

**You’re ready to continue when you can spot a limitation of a global feature-importance experiment** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.4 · Local Explanation Methods](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline). There you will explain why the reference input matters to a local explanation.

<!-- learning-navigation: start 16.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 4 of 8 in this chapter**
> 📍 Course step 301 of 579 · Current lesson 16.3
>
> **[Next → 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)**
>
> [← Previous · 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-3)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/03-global-methods/figures/16-3.png)

<!-- learning-navigation: end 16.3 bottom -->
