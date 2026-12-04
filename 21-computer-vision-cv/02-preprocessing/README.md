<!-- node-id: 21.2; role: topic -->
# Transform images and annotations together

**By the end of this unit, you can transform an image and its annotation consistently.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.2 Image Preprocessing and Augmentation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 21.2.1 | Section | [Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Transform images and annotations together](#lesson-21-2-part-1) · [2. Work it out · Transform an image and its annotation consistently](#lesson-21-2-part-2) · [3. Model and app · What must move with an image during a geometric transformation?](#lesson-21-2-part-3) · [Practice and answers](#lesson-21-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 3 of 14 in this chapter**
> 📍 Course step 363 of 579 · Current lesson 21.2
>
> **[Next → 21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)**
>
> [← Previous · 21.1 Read pixels and channels before choosing features](../01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-2)

<!-- learning-navigation: end 21.2 top -->

</details>

<a id="lesson-21-2-part-1"></a>

<p class="lesson-band"><strong>Topic 21.2 / Steps 1–3 · Transform images and annotations together</strong></p>

<a id="lesson-21-2-step-1"></a>

## 1. Introduction: build intuition

Draw a box on the left of a picture and flip the picture horizontally. Will a horizontal flip preserve the label?

An image transform must move its annotations consistently.

<a id="lesson-21-2-step-2"></a>

## 2. What it is and why it matters

It may preserve a parcel category but can reverse a written digit or directional sign. A two-column image becomes its column-reversed array. A box's x coordinates must change too. Resizing can distort aspect ratio; padding can preserve it with an explicit border. Crops may remove objects and need updated labels.

Normalize pixels to the expected range and use a pretrained model's own channel statistics and resize contract. Keep random augmentation in training and deterministic preprocessing in evaluation. Color jitter,blur,cutout,mixup,CutMix and RandAugment make different assumptions about labels. Torchvision and Albumentations can coordinate image,mask and box transforms. Verify coordinates using a tiny fixture before scaling.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Transform annotations with their images whenever training uses geometric augmentation.

<a id="lesson-21-2-part-2"></a>

<p class="lesson-band"><strong>Topic 21.2 / Steps 4–5 · Work it out · Transform an image and its annotation consistently</strong></p>

<a id="lesson-21-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![Image width 4. Box x interval\[0,2). Horizontal flip. New x interval\[2,4).](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw a box on the left of a picture and flip the picture horizontally. Use this case to transform an image and its annotation consistently.

**Worked reasoning.** The object moves to the right. An unchanged left-hand label now points to the wrong place.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>image</code> | <code>[[1, 2, 3, 4], [5, 6, 7, 8]]</code> |
| Line 3 · <code>box</code> | <code>[0, 0, 2, 2]</code> |
| Line 5 · <code>flipped_box</code> | <code>[2, 0, 4, 2]</code> |
| Terminal · final line | <code>[2, 0, 4, 2]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.2.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/02-preprocessing/examples/21.2.py`.

```python
import numpy as np
image = np.array([[1,2,3,4],[5,6,7,8]])
box = [0,0,2,2]
width = image.shape[1]
flipped_box = [width-box[2],box[1],width-box[0],box[3]]
print(image[:,::-1].tolist())
print(flipped_box)
```

Expected output

```text
[[4, 3, 2, 1], [8, 7, 6, 5]]
[2, 0, 4, 2]
```

**Read the result.** Flipping a row reverses its pixel order. The box coordinates must move too, or the rectangle would mark the old position while the object appears in its new one.

**Convolution.** Slide a small kernel across neighboring pixels and combine them. An all-ones symmetric 2-by-2 kernel divided by four averages the patch [[0,2],[4,6]] to 3. Shape, padding and stride determine which patches are evaluated.

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-21-2-part-3"></a>

<p class="lesson-band"><strong>Topic 21.2 / Steps 6–7 · Model and app · What must move with an image during a geometric transformation?</strong></p>

<a id="lesson-21-2-step-6"></a>

## 6. Show how to apply the concept to a model

An image transform must move its annotations consistently. Here named channels are encoded without introducing a spatial coordinate system.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Here named channels are encoded without introducing a spatial coordinate system.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-21-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use box[1,0,3,2]. Calculate its horizontal flip in width four. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.2.md) · [Fresh retry](practice/21.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md)

<a id="lesson-21-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An image transform must move its annotations consistently. Here named channels are encoded without introducing a spatial coordinate system.

**Check your understanding.** What must move with an image during a geometric transformation?

**Try it.** A training image is flipped horizontally while its annotation box stays fixed. What supervision error can result?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-2)

**You’re ready to continue when you can transform an image and its annotation consistently** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.2.1 · Choose Grayscale or Color](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters). There you will decide whether converting an image to grayscale would erase task information.

<!-- learning-navigation: start 21.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 3 of 14 in this chapter**
> 📍 Course step 363 of 579 · Current lesson 21.2
>
> **[Next → 21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)**
>
> [← Previous · 21.1 Read pixels and channels before choosing features](../01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-2)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.png)

<!-- learning-navigation: end 21.2 bottom -->
