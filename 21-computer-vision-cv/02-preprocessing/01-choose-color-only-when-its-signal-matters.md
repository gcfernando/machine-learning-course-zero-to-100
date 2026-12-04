<!-- node-id: 21.2.1; role: section -->
# Choose color only when its signal matters

**By the end of this unit, you can decide whether converting an image to grayscale would erase task information.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.2 Image Preprocessing and Augmentation](README.md#transform-images-and-annotations-together) → 21.2.1 Choose Grayscale or Color

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.2 · Image Preprocessing and Augmentation](README.md#transform-images-and-annotations-together) introduces how to transform an image and its annotation consistently.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Choose color only when its signal matters](#lesson-21-2-1-part-1) · [2. Work it out · Decide whether converting an image to grayscale would erase task information](#lesson-21-2-1-part-2) · [3. Model and app · Why do colors chosen for the teaching chart say nothing about image features in the data?](#lesson-21-2-1-part-3) · [Practice and answers](#lesson-21-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 4 of 14 in this chapter**
> 📍 Course step 364 of 579 · Current lesson 21.2.1
>
> **[Next → 21.3 Choose outputs for the vision question](../03-vision-tasks/README.md#choose-outputs-for-the-vision-question)**
>
> [← Previous · 21.2 Transform images and annotations together](README.md#transform-images-and-annotations-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-2-1)

<!-- learning-navigation: end 21.2.1 top -->

</details>

<a id="lesson-21-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 21.2.1 / Steps 1–3 · Choose color only when its signal matters</strong></p>

<a id="lesson-21-2-1-step-1"></a>

## 1. Introduction: build intuition

Imagine two colored marks with equal brightness. Could grayscale erase the class distinction?

The categories email and phone can be represented by colored marks for teaching.

<a id="lesson-21-2-1-step-2"></a>

## 2. What it is and why it matters

A red patch and a green patch can have different RGB vectors but similar intensities. Grayscale reduces a three-channel image to one channel and can save storage,but it can discard signal such as traffic-light color. Decide using the task and representative data.

The tiny red/green pair converts with Pillow's luminance convention and displays shapes. This is a preprocessing comparison,not a classifier evaluation. Match the same conversion during fitting and inference. When augmentation changes geometry,update boxes,masks and keypoints. Original PDF page5's grayscale example is conditional on relevance of color.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Keep color channels when hue carries task information that grayscale would erase.

<a id="lesson-21-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 21.2.1 / Steps 4–5 · Work it out · Decide whether converting an image to grayscale would erase task information</strong></p>

<a id="lesson-21-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![RGB red[255,0,0]. RGB green[0,255,0]. Grayscale shape1x2. Intensities76,150.](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Imagine two colored marks with equal brightness. Use this case to decide whether converting an image to grayscale would erase task information.

**Worked reasoning.** They can look identical after conversion to gray. Keep color if their distinction determines the answer.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>rgb</code> | <code>[[[255, 0, 0], [0, 255, 0]]]</code> |
| Line 4 · <code>gray</code> | <code>[[76, 150]]</code> |
| Terminal · final line | <code>[[76, 150]]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.2.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/02-preprocessing/examples/21.2.1.py`.

```python
import numpy as np
from PIL import Image
rgb = np.array([[[255,0,0],[0,255,0]]],dtype=np.uint8)
gray = np.array(Image.fromarray(rgb).convert("L"))
print(rgb.shape, gray.shape)
print(gray.tolist())
```

Expected output

```text
(1, 2, 3) (1, 2)
[[76, 150]]
```

**Read the result.** Two colored pixels have three channel values each. Converting to grayscale leaves two brightness values, 76 and 150. It discards the original channel combinations.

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

<a id="lesson-21-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 21.2.1 / Steps 6–7 · Model and app · Why do colors chosen for the teaching chart say nothing about image features in the data?</strong></p>

<a id="lesson-21-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

The categories email and phone can be represented by colored marks for teaching. Their display colors are not predictive image channels.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Their display colors are not predictive image channels.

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

<a id="quiz-21-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Replace the second pixel with blue[0,0,255]. Predict shape and inspect intensity. Explain why color names cannot be recovered uniquely. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.2.1.md) · [Fresh retry](practice/21.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The categories email and phone can be represented by colored marks for teaching. Their display colors are not predictive image channels.

**Check your understanding.** Why do colors chosen for the teaching chart say nothing about image features in the data?

**Try it.** A red and green signal have different meanings but identical grayscale brightness. What would grayscale conversion erase?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-2-1)

**You’re ready to continue when you can decide whether converting an image to grayscale would erase task information** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3 · Core Vision Tasks](../03-vision-tasks/README.md#choose-outputs-for-the-vision-question). There you will match a vision question to a class, a box or a pixel mask.

<!-- learning-navigation: start 21.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 4 of 14 in this chapter**
> 📍 Course step 364 of 579 · Current lesson 21.2.1
>
> **[Next → 21.3 Choose outputs for the vision question](../03-vision-tasks/README.md#choose-outputs-for-the-vision-question)**
>
> [← Previous · 21.2 Transform images and annotations together](README.md#transform-images-and-annotations-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-2-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.1.png)

<!-- learning-navigation: end 21.2.1 bottom -->
