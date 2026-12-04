<!-- node-id: 14.2.2; role: section -->
# Track a remembered gradient

**By the end of this unit, you can combine a retained update with a new gradient under a declared momentum rule.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → [14.2 Optimization Algorithms](README.md#take-a-step-using-the-objective-slope) → 14.2.2 Momentum and Adaptive Methods

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14.2 · Optimization Algorithms](README.md#take-a-step-using-the-objective-slope) introduces how to calculate one gradient-descent update from a slope and a step size.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Track a remembered gradient](#lesson-14-2-2-part-1) · [2. Work it out · Combine a retained update with a new gradient under a declared momentum rule](#lesson-14-2-2-part-2) · [3. Model and app · What extra state does a remembered gradient introduce?](#lesson-14-2-2-part-3) · [Practice and answers](#lesson-14-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 8 of 20 in this chapter**
> 📍 Course step 263 of 579 · Current lesson 14.2.2
>
> **[Next → 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)**
>
> [← Previous · 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2-2)

<!-- learning-navigation: end 14.2.2 top -->

</details>

<a id="lesson-14-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 14.2.2 / Steps 1–3 · Track a remembered gradient</strong></p>

<a id="lesson-14-2-2-step-1"></a>

## 1. Introduction: build intuition

With the rule new velocity equals half the previous velocity plus the current gradient, previous four and gradient one give three. What extra state does a remembered gradient introduce?

Keeping a running gradient can change the next step from the same starting probability.

<a id="lesson-14-2-2-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Momentum combines current gradients with a decaying remembered direction. Nesterov evaluates at a look-ahead location under its convention. AdaGrad accumulates squared gradients, while RMSProp uses a decaying average. Adam tracks first and second moments with bias correction. AdamW applies decay as a separate step. LAMB/LARS, Lion and Shampoo introduce different trust, sign or preconditioning choices and require their own tested contracts.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Use momentum-like state when gradients fluctuate. Save that state if training must resume.

<a id="lesson-14-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 14.2.2 / Steps 4–5 · Work it out · Combine a retained update with a new gradient under a declared momentum rule</strong></p>

<a id="lesson-14-2-2-step-4"></a>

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

![Track a remembered gradient. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** With the rule new velocity equals half the previous velocity plus the current gradient, previous four and gradient one give three. Use this case to combine a retained update with a new gradient under a declared momentum rule.

**Worked reasoning.** Check the convention before applying the velocity to a weight.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>gradient</code> | <code>2</code> |
| Line 2 · <code>velocity</code> | <code>0</code> |
| Line 9 · <code>values</code> | <code>[3, 2.8, 2.42]</code> |
| Terminal · final line | <code>[3.0, 2.8, 2.42]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.2.py`. The [complete script](examples/14.2.2.py) also writes the displayed plot. Its calculation is

```python
gradient=2.
velocity=0.
weight=3.
path=[weight]
for _ in range(2):
    velocity=.9*velocity+gradient
    weight-=.1*velocity
    path.append(weight)
values=path
labels=['Initial weight','After gradient 1','After gradient 2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[3.0, 2.8, 2.42]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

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

<a id="lesson-14-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 14.2.2 / Steps 6–7 · Model and app · What extra state does a remembered gradient introduce?</strong></p>

<a id="lesson-14-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Keeping a running gradient can change the next step from the same starting probability. Include that memory in any training checkpoint.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Include that memory in any training checkpoint.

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

<a id="quiz-14-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the gradients fixed at one and recompute both steps. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.2.md) · [Fresh retry](practice/14.2.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-14-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keeping a running gradient can change the next step from the same starting probability. Include that memory in any training checkpoint.

**Check your understanding.** What extra state does a remembered gradient introduce?

**Try it.** If the previous velocity is 2, its retention factor is 0.5 and the current gradient is 1, find the new velocity under v = 0.5v_old + g.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-2-2)

**You’re ready to continue when you can combine a retained update with a new gradient under a declared momentum rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.2.3 · Learning Rate Strategies](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule). There you will trace a schedule that changes the learning rate after each training pass.

<!-- learning-navigation: start 14.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 8 of 20 in this chapter**
> 📍 Course step 263 of 579 · Current lesson 14.2.2
>
> **[Next → 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)**
>
> [← Previous · 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.2.png)

<!-- learning-navigation: end 14.2.2 bottom -->
