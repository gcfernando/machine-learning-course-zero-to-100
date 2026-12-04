<!-- node-id: 21.1; role: topic -->
# Read pixels and channels before choosing features

**By the end of this unit, you can count pixel measurements from height, width and number of channels.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.1 Image Fundamentals

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Read pixels and channels before choosing features](#lesson-21-1-part-1) · [2. Work it out · Count pixel measurements from height, width and number of channels](#lesson-21-1-part-2) · [3. Model and app · Which image measurements are absent from a channel name?](#lesson-21-1-part-3) · [Practice and answers](#lesson-21-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 2 of 14 in this chapter**
> 📍 Course step 362 of 579 · Current lesson 21.1
>
> **[Next → 21.2 Transform images and annotations together](../02-preprocessing/README.md#transform-images-and-annotations-together)**
>
> [← Previous · 21 Computer vision from pixels to deployment contracts](../README.md#computer-vision-from-pixels-to-deployment-contracts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-1)

<!-- learning-navigation: end 21.1 top -->

</details>

<a id="lesson-21-1-part-1"></a>

<p class="lesson-band"><strong>Topic 21.1 / Steps 1–3 · Read pixels and channels before choosing features</strong></p>

<a id="lesson-21-1-step-1"></a>

## 1. Introduction: build intuition

A two-by-three image has six pixel positions. What numbers make a picture?

An image needs dimensions and pixel values.

<a id="lesson-21-1-step-2"></a>

## 2. What it is and why it matters

An 8-bit grayscale pixel stores one integer from0 to255. RGB stores three channels per pixel. An image array commonly has height,width,channels,while some model APIs expect channels,height,width. Check the layout explicitly. HSV separates hue,saturation and value; LAB offers another color representation. Conversions change interpretation,not the underlying scene.

Filtering combines neighboring pixels; Sobel estimates directional intensity changes and Canny adds smoothing,edge selection and connectivity. Morphology expands or shrinks binary shapes. Histogram equalization redistributes intensity contrast. SIFT,HOG and ORB summarize local patterns for lightweight classical matching. OpenCV,Pillow and scikit-image provide these operations. The tiny image exposes shape and normalization before model training.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Inspect image shape, channels and value range before computing visual features.

<a id="lesson-21-1-part-2"></a>

<p class="lesson-band"><strong>Topic 21.1 / Steps 4–5 · Work it out · Count pixel measurements from height, width and number of channels</strong></p>

<a id="lesson-21-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Grayscale2x2 pixels. Values0,64,128,255. float division by255. Normalized0,.25098,.501961,1.](../../assets/figures/21-computer-vision-cv/01-image-fundamentals/figures/21.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A two-by-three image has six pixel positions. Use this case to count pixel measurements from height, width and number of channels.

**Worked reasoning.** With three color channels each, it has eighteen channel values. A single-channel image of the same size has six.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>image</code> | <code>[[0, 64], [128, 255]]</code> |
| Terminal · final line | <code>horizontal change [64, 127]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/01-image-fundamentals/examples/21.1.py`.

```python
import numpy as np
image = np.array([[0,64],[128,255]],dtype=np.uint8)
print(image.shape, image.dtype)
print(np.round(image.astype(np.float32)/255,6).tolist())
print("horizontal change", (image.astype(int)[:,1]-image.astype(int)[:,0]).tolist())
```

Expected output

```text
(2, 2) uint8
[[0.0, 0.2509799897670746], [0.5019609928131104, 1.0]]
horizontal change [64, 127]
```

**Read the result.** The shape (2, 2) describes four pixel locations. Dividing each unsigned 8-bit value by 255 maps the endpoints to 0 and 1 while preserving the grid.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-21-1-part-3"></a>

<p class="lesson-band"><strong>Topic 21.1 / Steps 6–7 · Model and app · Which image measurements are absent from a channel name?</strong></p>

<a id="lesson-21-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

An image needs dimensions and pixel values. Reading the word phone from a CSV reveals neither shape nor color.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reading the word phone from a CSV reveals neither shape nor color.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-21-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Replace bottom-right255 with128. Report the normalized bottom row and explain why converting to float happens before division. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.1.md) · [Fresh retry](practice/21.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-21-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An image needs dimensions and pixel values. Reading the word phone from a CSV reveals neither shape nor color.

**Check your understanding.** Which image measurements are absent from a channel name?

**Try it.** A two-by-two RGB image has how many channel values? How many would a single-channel version have?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-1)

**You’re ready to continue when you can count pixel measurements from height, width and number of channels** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.2 · Image Preprocessing and Augmentation](../02-preprocessing/README.md#transform-images-and-annotations-together). There you will transform an image and its annotation consistently.

<!-- learning-navigation: start 21.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 2 of 14 in this chapter**
> 📍 Course step 362 of 579 · Current lesson 21.1
>
> **[Next → 21.2 Transform images and annotations together](../02-preprocessing/README.md#transform-images-and-annotations-together)**
>
> [← Previous · 21 Computer vision from pixels to deployment contracts](../README.md#computer-vision-from-pixels-to-deployment-contracts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/01-image-fundamentals/figures/21.1.png)

<!-- learning-navigation: end 21.1 bottom -->
