<!-- node-id: 21.3.4; role: section -->
# Match other vision outputs to their error units

**By the end of this unit, you can calculate a landmark’s localization error from two coordinate offsets.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.3 Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) → 21.3.4 Other Vision Tasks

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.3 · Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) introduces how to match a vision question to a class, a box or a pixel mask.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Match other vision outputs to their error units](#lesson-21-3-4-part-1) · [2. Work it out · Calculate a landmark’s localization error from two coordinate offsets](#lesson-21-3-4-part-2) · [3. Model and app · How would the unit of error change for an image keypoint?](#lesson-21-3-4-part-3) · [Practice and answers](#lesson-21-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 9 of 14 in this chapter**
> 📍 Course step 369 of 579 · Current lesson 21.3.4
>
> **[Next → 21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)**
>
> [← Previous · 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-4)

<!-- learning-navigation: end 21.3.4 top -->

</details>

<a id="lesson-21-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 21.3.4 / Steps 1–3 · Match other vision outputs to their error units</strong></p>

<a id="lesson-21-3-4-step-1"></a>

## 1. Introduction: build intuition

If the horizontal offset is zero and the vertical offset is five pixels, the distance is five pixels. How far is a predicted landmark from its target?

A probability error has no pixel or distance unit.

<a id="lesson-21-3-4-step-2"></a>

## 2. What it is and why it matters

A two-coordinate keypoint[3,4] is five pixels from[0,0]. Normalize by a meaningful scale only when the task defines one. Pose assembles keypoints; tracking maintains identities across frames; OCR produces text that needs character/word error measures; retrieval ranks images by embeddings.

Depth and3D point clouds require coordinate frames,units and calibration. Optical flow estimates apparent image motion rather than direct world motion. Face recognition and biometric matching need specific privacy,fairness and access evaluation. A geometric pixel-distance example avoids collecting biometric data and demonstrates the output/metric contract.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Score locations in pixels or calibrated physical units according to the downstream decision.

<a id="lesson-21-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 21.3.4 / Steps 4–5 · Work it out · Calculate a landmark’s localization error from two coordinate offsets</strong></p>

<a id="lesson-21-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Target keypoint[0,0]. Prediction[3,4]. Squared error9+16. Euclidean distance5pixels.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the horizontal offset is zero and the vertical offset is five pixels, the distance is five pixels. Use this case to calculate a landmark’s localization error from two coordinate offsets.

**Worked reasoning.** For two nonzero offsets, square both, add, then take the square root.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>predicted</code> | <code>[3, 4]</code> |
| Line 3 · <code>truth</code> | <code>[0, 0]</code> |
| Line 4 · <code>distance</code> | <code>5</code> |
| Terminal · final line | <code>5.0 pixels</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.4.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.4.py`.

```python
import math
predicted = (3,4)
truth = (0,0)
distance = math.dist(predicted,truth)
print(distance,"pixels")
```

Expected output

```text
5.0 pixels
```

**Read the result.** The estimated point is five pixels from its reference point. Converting this error to a physical distance would require a calibrated length per pixel.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-21-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 21.3.4 / Steps 6–7 · Model and app · How would the unit of error change for an image keypoint?</strong></p>

<a id="lesson-21-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

A probability error has no pixel or distance unit. A pose or depth estimate needs its own reference measurement and error scale.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A pose or depth estimate needs its own reference measurement and error scale.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-21-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use predicted(6,8) and target(0,0). Report pixel distance. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.4.md) · [Fresh retry](practice/21.3.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A probability error has no pixel or distance unit. A pose or depth estimate needs its own reference measurement and error scale.

**Check your understanding.** How would the unit of error change for an image keypoint?

**Try it.** A predicted image landmark is three pixels right and four pixels above its reference. What is the Euclidean localization error?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3-4)

**You’re ready to continue when you can calculate a landmark’s localization error from two coordinate offsets** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3.5 · Verify Region Metrics and Data Boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries). There you will test a region prediction on genuinely held-out scenes.

<!-- learning-navigation: start 21.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 9 of 14 in this chapter**
> 📍 Course step 369 of 579 · Current lesson 21.3.4
>
> **[Next → 21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)**
>
> [← Previous · 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-4)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.4.png)

<!-- learning-navigation: end 21.3.4 bottom -->
