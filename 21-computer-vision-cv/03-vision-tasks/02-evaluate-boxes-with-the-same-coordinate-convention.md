<!-- node-id: 21.3.2; role: section -->
# Evaluate boxes with the same coordinate convention

**By the end of this unit, you can calculate overlap between two boxes without double-counting shared area.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.3 Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) → 21.3.2 Object Detection

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.3 · Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) introduces how to match a vision question to a class, a box or a pixel mask.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluate boxes with the same coordinate convention](#lesson-21-3-2-part-1) · [2. Work it out · Calculate overlap between two boxes without double-counting shared area](#lesson-21-3-2-part-2) · [3. Model and app · Why is the coordinate convention essential when scoring boxes?](#lesson-21-3-2-part-3) · [Practice and answers](#lesson-21-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 7 of 14 in this chapter**
> 📍 Course step 367 of 579 · Current lesson 21.3.2
>
> **[Next → 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)**
>
> [← Previous · 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-2)

<!-- learning-navigation: end 21.3.2 top -->

</details>

<a id="lesson-21-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 21.3.2 / Steps 1–3 · Evaluate boxes with the same coordinate convention</strong></p>

<a id="lesson-21-3-2-step-1"></a>

## 1. Introduction: build intuition

How much do two boxes overlap?

Bounding boxes require a coordinate convention and an image extent.

<a id="lesson-21-3-2-step-2"></a>

## 2. What it is and why it matters

Use half-open coordinates[x1,y1,x2,y2]. A=[0,0,2,2] and B=[1,1,3,3] each have area4. Their intersection is the unit square[1,1,2,2],area1. Union4+4-1=7,so IoU is1/7. Match predictions to ground-truth objects by class and IoU before calculating precision/recall.

Anchors supply candidate box shapes; NMS removes overlapping candidate detections by a declared score order and threshold. Two-stage detectors propose then classify regions,one-stage families predict candidates densely,and DETR-family models formulate set prediction with matching. mAP aggregates precision-recall evidence under a specified benchmark convention,IoU thresholds and class averaging. A single IoU value is not mAP.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Declare the box coordinate convention before comparing localization scores.

<a id="lesson-21-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 21.3.2 / Steps 4–5 · Work it out · Calculate overlap between two boxes without double-counting shared area</strong></p>

<a id="lesson-21-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![BoxA area4. BoxB area4. Intersection1;union7. IoU1/7=.142857.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two boxes cover three pixels each and share two. Use this case to calculate overlap between two boxes without double-counting shared area.

**Worked reasoning.** Their union has three plus three minus two, or four pixels. Intersection over union is two fourths.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>0.142857</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.2.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.2.py`.

```python
def iou(a,b):
    width = max(0,min(a[2],b[2])-max(a[0],b[0]))
    height = max(0,min(a[3],b[3])-max(a[1],b[1]))
    intersection = width*height
    area = lambda q:(q[2]-q[0])*(q[3]-q[1])
    union = area(a)+area(b)-intersection
    return intersection/union if union else None
print(round(iou([0,0,2,2],[1,1,3,3]),6))
```

Expected output

```text
0.142857
```

**Read the result.** The boxes overlap over one seventh of their union, about 0.143. Recalculate both areas with the same endpoint convention before comparing two implementations.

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

<a id="lesson-21-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 21.3.2 / Steps 6–7 · Model and app · Why is the coordinate convention essential when scoring boxes?</strong></p>

<a id="lesson-21-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Bounding boxes require a coordinate convention and an image extent. No call-table field measures either.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

No call-table field measures either.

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

<a id="quiz-21-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Compare A with[0,0,1,1]. Compute IoU and whether it meets thresholds.25 and.5. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.2.md) · [Fresh retry](practice/21.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Bounding boxes require a coordinate convention and an image extent. No call-table field measures either.

**Check your understanding.** Why is the coordinate convention essential when scoring boxes?

**Try it.** Two boxes cover four pixels each and share one. Calculate their intersection over union using consistent pixel boundaries.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3-2)

**You’re ready to continue when you can calculate overlap between two boxes without double-counting shared area** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3.3 · Segmentation](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances). There you will distinguish labeling foreground pixels from separating individual objects.

<!-- learning-navigation: start 21.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 7 of 14 in this chapter**
> 📍 Course step 367 of 579 · Current lesson 21.3.2
>
> **[Next → 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)**
>
> [← Previous · 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-2)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.2.png)

<!-- learning-navigation: end 21.3.2 bottom -->
