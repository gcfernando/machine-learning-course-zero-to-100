<!-- node-id: 21.4.1; role: section -->
# Distinguish object motion from camera motion

**By the end of this unit, you can estimate relative motion after accounting for camera movement.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.4 Video Understanding](README.md#sample-video-with-a-temporal-question) → 21.4.1 Analyze Motion in Video

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.4 · Video Understanding](README.md#sample-video-with-a-temporal-question) introduces how to check whether frame sampling can miss a short event.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish object motion from camera motion](#lesson-21-4-1-part-1) · [2. Work it out · Estimate relative motion after accounting for camera movement](#lesson-21-4-1-part-2) · [3. Model and app · What measurements would distinguish camera motion from object motion?](#lesson-21-4-1-part-3) · [Practice and answers](#lesson-21-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 12 of 14 in this chapter**
> 📍 Course step 372 of 579 · Current lesson 21.4.1
>
> **[Next → 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)**
>
> [← Previous · 21.4 Sample video with a temporal question](README.md#sample-video-with-a-temporal-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-4-1)

<!-- learning-navigation: end 21.4.1 top -->

</details>

<a id="lesson-21-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 21.4.1 / Steps 1–3 · Distinguish object motion from camera motion</strong></p>

<a id="lesson-21-4-1-step-1"></a>

## 1. Introduction: build intuition

A background point moves right one pixel and a foreground object moves right four. What moved between two frames?

Motion estimates need positions observed over time plus a frame of reference.

<a id="lesson-21-4-1-step-2"></a>

## 2. What it is and why it matters

A keypoint shifts from[2,3] to[5,3],a three-pixel horizontal displacement. If the camera accounts for two of those pixels,the relative residual is one. Optical flow describes apparent image displacement. It relies on assumptions such as brightness consistency and local motion structure,which occlusion,lighting and texture can violate.

Compare raw clips,frame intervals and camera motion before interpreting flow as object velocity. Dividing by elapsed time gives pixels per second,not meters per second without scene calibration. Keep clips from one recording together in validation.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Compensate for camera motion when estimating object motion relative to a scene.

<a id="lesson-21-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 21.4.1 / Steps 4–5 · Work it out · Estimate relative motion after accounting for camera movement</strong></p>

<a id="lesson-21-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Apparent displacement[3,0]px. Camera displacement[2,0]px. Residual[1,0]px. Over.5sec ->[2,0]px/sec.](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A background point moves right one pixel and a foreground object moves right four. Use this case to estimate relative motion after accounting for camera movement.

**Worked reasoning.** Under a common translation assumption, the object moves about three pixels relative to the background.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>before</code> | <code>[2, 3]</code> |
| Line 2 · <code>after</code> | <code>[5, 3]</code> |
| Line 6 · <code>relative</code> | <code>[1, 0]</code> |
| Terminal · final line | <code>[3.0, 0.0] [1.0, 0.0] [2.0, 0.0]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.4.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/04-video/examples/21.4.1.py`.

```python
before = (2.,3.)
after = (5.,3.)
seconds = .5
flow = [b-a for a,b in zip(before,after)]
camera = [2.,0.]
relative = [f-c for f,c in zip(flow,camera)]
print(flow,relative,[x/seconds for x in relative])
```

Expected output

```text
[3.0, 0.0] [1.0, 0.0] [2.0, 0.0]
```

**Read the result.** The observed displacement is three units horizontally. Subtract the one-unit camera displacement to obtain two units of relative object motion.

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

<a id="lesson-21-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 21.4.1 / Steps 6–7 · Model and app · What measurements would distinguish camera motion from object motion?</strong></p>

<a id="lesson-21-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Motion estimates need positions observed over time plus a frame of reference. A timestamp and channel alone supply no motion evidence.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A timestamp and channel alone supply no motion evidence.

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

<a id="quiz-21-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use camera displacement[1,0]. Compute residual and pixel velocity. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.4.1.md) · [Fresh retry](practice/21.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Motion estimates need positions observed over time plus a frame of reference. A timestamp and channel alone supply no motion evidence.

**Check your understanding.** What measurements would distinguish camera motion from object motion?

**Try it.** An object shifts five pixels right while a stationary background point shifts two pixels right. Estimate motion relative to the background.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-4-1)

**You’re ready to continue when you can estimate relative motion after accounting for camera movement** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.5 · Multimodal Vision](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding). There you will test whether a model uses the relationship between an image and its caption.

<!-- learning-navigation: start 21.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 12 of 14 in this chapter**
> 📍 Course step 372 of 579 · Current lesson 21.4.1
>
> **[Next → 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)**
>
> [← Previous · 21.4 Sample video with a temporal question](README.md#sample-video-with-a-temporal-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-4-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.1.png)

<!-- learning-navigation: end 21.4.1 bottom -->
