<!-- node-id: 21.3.1; role: section -->
# Classify a small image before scaling architectures

**By the end of this unit, you can design a held-out check that goes beyond memorizing extreme examples.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.3 Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) → 21.3.1 Image Classification

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.3 · Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) introduces how to match a vision question to a class, a box or a pixel mask.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Classify a small image before scaling architectures](#lesson-21-3-1-part-1) · [2. Work it out · Design a held-out check that goes beyond memorizing extreme examples](#lesson-21-3-1-part-2) · [3. Model and app · What must be defined before an image classifier can be compared with the call baseline?](#lesson-21-3-1-part-3) · [Practice and answers](#lesson-21-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 6 of 14 in this chapter**
> 📍 Course step 366 of 579 · Current lesson 21.3.1
>
> **[Next → 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)**
>
> [← Previous · 21.3 Choose outputs for the vision question](README.md#choose-outputs-for-the-vision-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-1)

<!-- learning-navigation: end 21.3.1 top -->

</details>

<a id="lesson-21-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 21.3.1 / Steps 1–3 · Classify a small image before scaling architectures</strong></p>

<a id="lesson-21-3-1-step-1"></a>

## 1. Introduction: build intuition

A classifier recognizes only a solid black and a solid white training patch. What label should one image receive?

Before training an image classifier, define its image source and label.

<a id="lesson-21-3-1-step-2"></a>

## 2. What it is and why it matters

A transparent bright/dark classifier compares mean pixel intensity with a declared threshold. It is a baseline for our synthetic task,with no learned invariance. A CNN learns spatial filters; ViT uses patch tokens and attention; Swin uses shifted local windows; ConvNeXt modernizes convolutional blocks. Their suitability depends on data,budget and evaluation.

Transfer from ImageNet or self-supervised backbones requires the associated preprocessing,label mapping and license. Freeze a head or fine-tune only on permitted fitting data. Compare a declared baseline,report slices such as lighting,and retain group-separated final scenes.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Test a simple image rule before attributing success to an architecture’s ability to recognize shape.

<a id="lesson-21-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 21.3.1 / Steps 4–5 · Work it out · Design a held-out check that goes beyond memorizing extreme examples</strong></p>

<a id="lesson-21-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Mean pixel intensity. Threshold127. All black ->class0. All white ->class1.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A classifier recognizes only a solid black and a solid white training patch. Use this case to design a held-out check that goes beyond memorizing extreme examples.

**Worked reasoning.** Try new labeled images with varied brightness and backgrounds to see if the intended pattern transfers.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>images</code> | <code>[[[0, 0], [0, 0]], [[255, 255], [255, 255]]]</code> |
| Line 3 · <code>threshold</code> | <code>127</code> |
| Terminal · final line | <code>255.0 1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.1.py`.

```python
import numpy as np
images = [np.zeros((2,2)),np.full((2,2),255)]
threshold = 127
for image in images:
    print(float(image.mean()),int(image.mean()>threshold))
```

Expected output

```text
0.0 0
255.0 1
```

**Read the result.** The dark example has mean intensity 0 and the bright one has mean 255. This fixture can be classified from brightness alone. Testing shape recognition would require different examples.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-21-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 21.3.1 / Steps 6–7 · Model and app · What must be defined before an image classifier can be compared with the call baseline?</strong></p>

<a id="lesson-21-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Before training an image classifier, define its image source and label. Use the tabular baseline to explain what extra evidence an image should add.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the tabular baseline to explain what extra evidence an image should add.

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

<a id="quiz-21-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Classify image[[0,255],[0,255]] at threshold127. What happens if threshold becomes128? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.1.md) · [Fresh retry](practice/21.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Before training an image classifier, define its image source and label. Use the tabular baseline to explain what extra evidence an image should add.

**Check your understanding.** What must be defined before an image classifier can be compared with the call baseline?

**Try it.** A classifier separates all-black from all-white miniature images. What further check would test whether it learned shape?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3-1)

**You’re ready to continue when you can design a held-out check that goes beyond memorizing extreme examples** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3.2 · Object Detection](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention). There you will calculate overlap between two boxes without double-counting shared area.

<!-- learning-navigation: start 21.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 6 of 14 in this chapter**
> 📍 Course step 366 of 579 · Current lesson 21.3.1
>
> **[Next → 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)**
>
> [← Previous · 21.3 Choose outputs for the vision question](README.md#choose-outputs-for-the-vision-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.1.png)

<!-- learning-navigation: end 21.3.1 bottom -->
