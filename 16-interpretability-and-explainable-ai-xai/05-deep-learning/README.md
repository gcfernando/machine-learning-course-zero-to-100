<!-- node-id: 16.5; role: topic -->
# Check a gradient attribution against its output difference

**By the end of this unit, you can check whether additive contributions account for the difference from a baseline.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [16 Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) → 16.5 Deep Learning Interpretability

**Before you begin.** [4.4.5 · Choose an action using expected loss](../../04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) · [8.5.4 · Measure importance on a held-out development set](../../08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

**Build on the parent lesson.** [16 · Interpretability and Explainable AI (XAI)](../README.md#interpretability-and-explainable-ai) introduces how to distinguish an explanation of a model score from a claim about a real-world cause.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Check a gradient attribution against its output difference](#lesson-16-5-part-1) · [2. Work it out · Check whether additive contributions account for the difference from a baseline](#lesson-16-5-part-2) · [3. Model and app · Why might a derivative at one count fail to predict a large finite change?](#lesson-16-5-part-3) · [Practice and answers](#lesson-16-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 6 of 8 in this chapter**
> 📍 Course step 303 of 579 · Current lesson 16.5
>
> **[Next → 16.6 Test the limits before communicating an explanation](../06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation)**
>
> [← Previous · 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-5)

<!-- learning-navigation: end 16.5 top -->

</details>

<a id="lesson-16-5-part-1"></a>

<p class="lesson-band"><strong>Topic 16.5 / Steps 1–3 · Check a gradient attribution against its output difference</strong></p>

<a id="lesson-16-5-step-1"></a>

## 1. Introduction: build intuition

A baseline of 0.2 and a prediction of 0.35 differ by 0.15. Can a gradient explain a saturated network?

A local derivative describes an infinitesimal change.

<a id="lesson-16-5-step-2"></a>

## 2. What it is and why it matters

A saliency map is a local derivative of a selected output with respect to inputs. Its magnitude depends on the output scale and point. Integrated Gradients accumulates derivatives along a path from a declared baseline and multiplies by the input change. Under the appropriate differentiability/integration conditions, attributions sum to the output difference.

Use a tiny smooth model f(x1,x2)=x1*x2+x1 and zero baseline. Along the straight path to (2,3), its gradients are [3a+1,2a] at path fraction a. Averaging over a from zero to one gives [2.5,1], which multiplied by [2,3] gives [5,3]. The implementation uses midpoint integration, which is exact here because the gradient along the path is linear.

Grad-CAM uses gradients and convolutional activations for a spatial class map. TCAV uses concept directions and directional sensitivity. Attention weights describe one mechanism’s weighting and are not automatically faithful explanations. Mechanistic interpretability investigates internal features, circuits, sparse autoencoders and probes; probes can detect decodable information without proving the model causally uses it. Model randomization, baseline changes, perturbation tests and stability checks help assess an explanation. This analytic bridge is CPU-runnable and does not claim to validate a large vision model.

**In the shared project.** An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

<a id="lesson-16-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Check an attribution against the difference between outputs on a common scale and at stated endpoints.

<a id="lesson-16-5-part-2"></a>

<p class="lesson-band"><strong>Topic 16.5 / Steps 4–5 · Work it out · Check whether additive contributions account for the difference from a baseline</strong></p>

<a id="lesson-16-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![Input query — [2,3]. Fitting and representation — Check a gradient attribution against its output difference. Checked result — 8.0 8.0.](../../assets/figures/16-interpretability-and-explainable-ai-xai/05-deep-learning/figures/16-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-16-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A baseline of 0.2 and a prediction of 0.35 differ by 0.15. Use this case to check whether additive contributions account for the difference from a baseline.

**Worked reasoning.** On that same output scale, contributions claimed to be additive should sum to 0.15.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 16.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[2, 3]</code> |
| Line 3 · <code>x</code> | <code>[2, 3]</code> |
| Line 8 · <code>output</code> | <code>8</code> |
| Terminal · final line | <code>8.0 8.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-5.py) contains

```python
import numpy as np
query = [2,3]
x=np.asarray(query,dtype=float)
alphas=(np.arange(100)+.5)/100
path=alphas[:,None]*x
average_gradient=np.column_stack([path[:,1]+1,path[:,0]]).mean(axis=0)
attribution=x*average_gradient
output=x[0]*x[1]+x[0]
print(np.round(attribution,4).tolist())
print(round(float(attribution.sum()),4),float(output))
assert np.isclose(attribution.sum(),output,atol=1e-12)
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/05-deep-learning/examples/16-5.py
```

Expected output

```text
[5.0, 3.0]
8.0 8.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The baseline and selected output determine the path attribution. A successful completeness check still needs model-faithfulness and data-plausibility assessment. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-16-5-part-3"></a>

<p class="lesson-band"><strong>Topic 16.5 / Steps 6–7 · Model and app · Why might a derivative at one count fail to predict a large finite change?</strong></p>

<a id="lesson-16-5-step-6"></a>

## 6. Show how to apply the concept to a model

A local derivative describes an infinitesimal change. A finite probe over several contacts also depends on how the slope varies.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A finite probe over several contacts also depends on how the slope varies.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-16-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-5.md) · [Fresh retry](practice/16-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-16-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A local derivative describes an infinitesimal change. A finite probe over several contacts also depends on how the slope varies.

**Check your understanding.** Why might a derivative at one count fail to predict a large finite change?

**Try it.** In an illustrative additive explanation the baseline output is 0.25 and the call’s output is 0.33. What should contributions sum to on this same scale?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-16-5)

**You’re ready to continue when you can check whether additive contributions account for the difference from a baseline** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.6 · Limitations and Good Practice](../06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation). There you will check whether a suggested change is feasible for the person receiving it.

<!-- learning-navigation: start 16.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 6 of 8 in this chapter**
> 📍 Course step 303 of 579 · Current lesson 16.5
>
> **[Next → 16.6 Test the limits before communicating an explanation](../06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation)**
>
> [← Previous · 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-5)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/05-deep-learning/figures/16-5.png)

<!-- learning-navigation: end 16.5 bottom -->
