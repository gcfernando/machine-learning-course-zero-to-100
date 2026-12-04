<!-- node-id: 13.1.3; role: section -->
# Use consistency without inventing target evidence

**By the end of this unit, you can judge whether an input change should preserve a guessed label.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.1 Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) → 13.1.3 Modern Deep Semi-Supervised Methods

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.1 · Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) introduces how to distinguish a guessed training label from a verified outcome.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Use consistency without inventing target evidence](#lesson-13-1-3-part-1) · [2. Work it out · Judge whether an input change should preserve a guessed label](#lesson-13-1-3-part-2) · [3. Model and app · Would swapping email and phone necessarily preserve the target?](#lesson-13-1-3-part-3) · [Practice and answers](#lesson-13-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 5 of 14 in this chapter**
> 📍 Course step 246 of 579 · Current lesson 13.1.3
>
> **[Next → 13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)**
>
> [← Previous · 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-3)

<!-- learning-navigation: end 13.1.3 top -->

</details>

<a id="lesson-13-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 13.1.3 / Steps 1–3 · Use consistency without inventing target evidence</strong></p>

<a id="lesson-13-1-3-step-1"></a>

## 1. Introduction: build intuition

Changing harmless formatting can preserve the meaning of a record. Should two valid views of one input agree?

A transformation that swaps email for phone may change meaning.

<a id="lesson-13-1-3-step-2"></a>

## 2. What it is and why it matters

Consistency regularization penalizes disagreement between predictions after label-preserving perturbations. A Pi-model compares noisy passes; Mean Teacher averages model weights to construct a smoother target. MixMatch blends sharpening, guessed labels and mixed inputs. FixMatch uses confident predictions from weak augmentation as targets for stronger augmentation.

The tiny calculation measures a squared probability difference and applies a confidence gate. It illustrates the loss contract, without training a full image model. A rotation may change a digit's class, so augmentation must be justified for the task. Unlabeled out-of-domain examples and confidently wrong targets can damage results. Compare fixed labeled-only and semi-supervised training under equal budgets.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Use consistency training only with perturbations expected to preserve target meaning.

<a id="lesson-13-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 13.1.3 / Steps 4–5 · Work it out · Judge whether an input change should preserve a guessed label</strong></p>

<a id="lesson-13-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Weak view probability.95. Strong view probability.8. Squared difference.0225. Gate weak confidence >=.9.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Changing harmless formatting can preserve the meaning of a record. Use this case to judge whether an input change should preserve a guessed label.

**Worked reasoning.** Switching phone to email changes a real input. Test the assumption before requiring identical predictions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>weak_probability</code> | <code>0.95</code> |
| Line 2 · <code>strong_probability</code> | <code>0.8</code> |
| Line 6 · <code>teacher</code> | <code>0.72</code> |
| Terminal · final line | <code>0.72</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.3.py`.

```python
weak_probability = .95
strong_probability = .8
threshold = .9
consistency = (weak_probability-strong_probability)**2
print(round(consistency,6), weak_probability>=threshold)
teacher = .9*.7 + .1*.9
print(round(teacher,6))
```

Expected output

```text
0.0225 True
0.72
```

**Read the result.** The difference between 0.95 and 0.80 is 0.15. Squaring gives 0.0225. The Boolean checks the confidence threshold; it cannot tell you whether the predicted class is correct.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-13-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 13.1.3 / Steps 6–7 · Model and app · Would swapping email and phone necessarily preserve the target?</strong></p>

<a id="lesson-13-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

A transformation that swaps email for phone may change meaning. Consistency training needs a transformation that preserves the target.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Consistency training needs a transformation that preserves the target.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-13-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set strong probability to .9. Compute the consistency penalty and explain the confidence gate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.3.md) · [Fresh retry](practice/13.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A transformation that swaps email for phone may change meaning. Consistency training needs a transformation that preserves the target.

**Check your understanding.** Would swapping email and phone necessarily preserve the target?

**Try it.** Should changing the raw plan from phone to email automatically be treated as a harmless perturbation for a consistency loss?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-1-3)

**You’re ready to continue when you can judge whether an input change should preserve a guessed label** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.1.4 · Semi-Supervised Regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression). There you will evaluate guessed numerical targets using independently observed values.

<!-- learning-navigation: start 13.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 5 of 14 in this chapter**
> 📍 Course step 246 of 579 · Current lesson 13.1.3
>
> **[Next → 13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)**
>
> [← Previous · 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.3.png)

<!-- learning-navigation: end 13.1.3 bottom -->
