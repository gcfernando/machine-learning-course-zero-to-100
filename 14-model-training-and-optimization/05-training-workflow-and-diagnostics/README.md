<!-- node-id: 14.5; role: topic -->
# Compare training progress with development behavior

**By the end of this unit, you can use development results to decide when to stop training.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → 14.5 Training Workflow and Diagnostics

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 14.5.1 | Section | [Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning) |

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14 · Model Training and Optimization](../README.md#model-training-and-optimization) introduces how to predict how moving a probability toward its observed answer changes training loss.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Compare training progress with development behavior](#lesson-14-5-part-1) · [2. Work it out · Use development results to decide when to stop training](#lesson-14-5-part-2) · [3. Model and app · Which comparison can reveal problems despite falling training loss?](#lesson-14-5-part-3) · [Practice and answers](#lesson-14-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 19 of 20 in this chapter**
> 📍 Course step 274 of 579 · Current lesson 14.5
>
> **[Next → 14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)**
>
> [← Previous · 14.4.3 Audit an automated selection result](../04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-5)

<!-- learning-navigation: end 14.5 top -->

</details>

<a id="lesson-14-5-part-1"></a>

<p class="lesson-band"><strong>Topic 14.5 / Steps 1–3 · Compare training progress with development behavior</strong></p>

<a id="lesson-14-5-step-1"></a>

## 1. Introduction: build intuition

If the declared rule keeps the lowest validation loss, two worsening validation scores need not replace an earlier checkpoint. Which comparison can reveal problems despite falling training loss?

Falling training error alone says little about later customers.

<a id="lesson-14-5-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A learning curve changes training-set size. A validation curve changes a hyperparameter. Both need the correct partition and a clearly stated metric. A tiny-batch overfit check can expose implementation errors, but it does not establish generalization. Record seeds, data versions, dependency versions and deterministic-operation settings with the run.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Compare learning curves when deciding whether to continue fitting, change capacity or investigate a bug.

<a id="lesson-14-5-part-2"></a>

<p class="lesson-band"><strong>Topic 14.5 / Steps 4–5 · Work it out · Use development results to decide when to stop training</strong></p>

<a id="lesson-14-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Compare training progress with development behavior. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the declared rule keeps the lowest validation loss, two worsening validation scores need not replace an earlier checkpoint. Use this case to use development results to decide when to stop training.

**Worked reasoning.** The latest weights need not be the selected ones.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[1, 0.6, 0.3, 0.1]</code> |
| Line 2 · <code>validation</code> | <code>[1.2, 0.9, 0.8, 1]</code> |
| Line 3 · <code>values</code> | <code>[1.2, 0.9, 0.8, 1]</code> |
| Terminal · final line | <code>[1.2, 0.9, 0.8, 1.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/05-training-workflow-and-diagnostics/examples/14.5.py`. The [complete script](examples/14.5.py) also writes the displayed plot. Its calculation is

```python
training=[1.,.6,.3,.1]
validation=[1.2,.9,.8,1.]
values=validation
labels=['Size 2','Size 4','Size 6','Size 8']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.2, 0.9, 0.8, 1.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-14-5-part-3"></a>

<p class="lesson-band"><strong>Topic 14.5 / Steps 6–7 · Model and app · Which comparison can reveal problems despite falling training loss?</strong></p>

<a id="lesson-14-5-step-6"></a>

## 6. Show how to apply the concept to a model

Falling training error alone says little about later customers. Compare held-out error against the constant subscription rate.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare held-out error against the constant subscription rate.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-14-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> The training error keeps falling while development error rises after size six. Name a hypothesis and one permitted check. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.5.md) · [Fresh retry](practice/14.5.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md)

[Generate measured learning and validation curves](../labs/README.md)

<a id="lesson-14-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Falling training error alone says little about later customers. Compare held-out error against the constant subscription rate.

**Check your understanding.** Which comparison can reveal problems despite falling training loss?

**Try it.** Training loss keeps falling while held-out loss rises for several epochs. What decision would a predeclared early-stopping rule make?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-5)

**You’re ready to continue when you can use development results to decide when to stop training** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.5.1 · Instrument Optimization and Tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning). There you will check an analytic gradient against a small numerical change in loss.

<!-- learning-navigation: start 14.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 19 of 20 in this chapter**
> 📍 Course step 274 of 579 · Current lesson 14.5
>
> **[Next → 14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)**
>
> [← Previous · 14.4.3 Audit an automated selection result](../04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-5)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.png)

<!-- learning-navigation: end 14.5 bottom -->
