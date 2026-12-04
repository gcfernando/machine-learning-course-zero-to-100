<!-- node-id: 21.3; role: topic -->
# Choose outputs for the vision question

**By the end of this unit, you can match a vision question to a class, a box or a pixel mask.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.3 Core Vision Tasks

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 21.3.1 | Section | [Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures) |
| 21.3.2 | Section | [Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention) |
| 21.3.3 | Section | [Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances) |
| 21.3.4 | Section | [Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units) |
| 21.3.5 | Section | [Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Choose outputs for the vision question](#lesson-21-3-part-1) · [2. Work it out · Match a vision question to a class, a box or a pixel mask](#lesson-21-3-part-2) · [3. Model and app · What output would distinguish object detection from subscription classification?](#lesson-21-3-part-3) · [Practice and answers](#lesson-21-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 5 of 14 in this chapter**
> 📍 Course step 365 of 579 · Current lesson 21.3
>
> **[Next → 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)**
>
> [← Previous · 21.2.1 Choose color only when its signal matters](../02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3)

<!-- learning-navigation: end 21.3 top -->

</details>

<a id="lesson-21-3-part-1"></a>

<p class="lesson-band"><strong>Topic 21.3 / Steps 1–3 · Choose outputs for the vision question</strong></p>

<a id="lesson-21-3-step-1"></a>

## 1. Introduction: build intuition

Asking “what is in this picture?” may need one label. Does the application need a category,a region or a mask?

A box, a mask and a class probability answer different questions.

<a id="lesson-21-3-step-2"></a>

## 2. What it is and why it matters

Classification assigns a label to an image. Detection locates objects with boxes. Segmentation labels pixels; instances distinguish separate objects of one category. Pose estimates landmark coordinates. The output contract determines annotation effort,evaluation and failure handling.

Start with a tiny geometric fixture and a transparent baseline. A thresholded bright region can supply a mask on synthetic data while failing real lighting changes. Keep originals and related views in the same scene/person/source group. A near-duplicate image across train and final evaluation can inflate apparent generalization.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Choose classification, detection or segmentation by the spatial answer the user needs.

<a id="lesson-21-3-part-2"></a>

<p class="lesson-band"><strong>Topic 21.3 / Steps 4–5 · Work it out · Match a vision question to a class, a box or a pixel mask</strong></p>

<a id="lesson-21-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![3x3 image. Bright2x2 bottom-right. Threshold gives pixel mask. Box[1,1,3,3].](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Asking “what is in this picture?” may need one label. Use this case to match a vision question to a class, a box or a pixel mask.

**Worked reasoning.** Asking “where?” needs a location. Asking “which pixels?” needs a mask covering the corresponding positions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>image</code> | <code>[[0, 0, 0], [0, 255, 255], [0, 255, 255]]</code> |
| Line 3 · <code>mask</code> | <code>[[False, False, False], [False, True, True], [False, True, True]]</code> |
| Line 5 · <code>box</code> | <code>[1, 1, 3, 3]</code> |
| Terminal · final line | <code>[1, 1, 3, 3]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.py`.

```python
import numpy as np
image = np.array([[0,0,0],[0,255,255],[0,255,255]])
mask = image > 127
rows, columns = np.where(mask)
box = [int(columns.min()),int(rows.min()),int(columns.max()+1),int(rows.max()+1)]
print(mask.astype(int).tolist())
print(box)
```

Expected output

```text
[[0, 0, 0], [0, 1, 1], [0, 1, 1]]
[1, 1, 3, 3]
```

**Read the result.** The four ones in the mask identify individual bright pixels. The four numbers in the box describe their enclosing rectangle. Those outputs support different questions about the object.

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-21-3-part-3"></a>

<p class="lesson-band"><strong>Topic 21.3 / Steps 6–7 · Model and app · What output would distinguish object detection from subscription classification?</strong></p>

<a id="lesson-21-3-step-6"></a>

## 6. Show how to apply the concept to a model

A box, a mask and a class probability answer different questions. This demo returns a subscription probability and a contact decision.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

This demo returns a subscription probability and a contact decision.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-21-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Move the bright square to the top-left two-by-two region. Compute its mask and half-open box. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.md) · [Fresh retry](practice/21.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md)
- [21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md)
- [21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md)
- [21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md)
- [21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md)

<a id="lesson-21-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A box, a mask and a class probability answer different questions. This demo returns a subscription probability and a contact decision.

**Check your understanding.** What output would distinguish object detection from subscription classification?

**Try it.** Choose the necessary output for each miniature task: identify a type of image, locate an object, and label every pixel.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3)

**You’re ready to continue when you can match a vision question to a class, a box or a pixel mask** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3.1 · Image Classification](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures). There you will design a held-out check that goes beyond memorizing extreme examples.

<!-- learning-navigation: start 21.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 5 of 14 in this chapter**
> 📍 Course step 365 of 579 · Current lesson 21.3
>
> **[Next → 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)**
>
> [← Previous · 21.2.1 Choose color only when its signal matters](../02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.png)

<!-- learning-navigation: end 21.3 bottom -->
