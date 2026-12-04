<!-- node-id: 21.4; role: topic -->
# Sample video with a temporal question

**By the end of this unit, you can check whether frame sampling can miss a short event.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.4 Video Understanding

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 21.4.1 | Section | [Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Sample video with a temporal question](#lesson-21-4-part-1) · [2. Work it out · Check whether frame sampling can miss a short event](#lesson-21-4-part-2) · [3. Model and app · Why are two customer calls not automatically video frames?](#lesson-21-4-part-3) · [Practice and answers](#lesson-21-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 11 of 14 in this chapter**
> 📍 Course step 371 of 579 · Current lesson 21.4
>
> **[Next → 21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)**
>
> [← Previous · 21.3.5 Audit region metrics and scene boundaries](../03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-4)

<!-- learning-navigation: end 21.4 top -->

</details>

<a id="lesson-21-4-part-1"></a>

<p class="lesson-band"><strong>Topic 21.4 / Steps 1–3 · Sample video with a temporal question</strong></p>

<a id="lesson-21-4-step-1"></a>

## 1. Introduction: build intuition

Mark an event at frame five. Could frame sampling miss a short event?

Frames need a sampling interval and event identity.

<a id="lesson-21-4-step-2"></a>

## 2. What it is and why it matters

A clip has frames at0,1,2,3 seconds. Sampling every two seconds sees0 and2. An event appearing only at1 can disappear. State frame rate,clip duration,sampling and label time window. Action recognition assigns an activity to a clip; temporal localization additionally identifies its interval.

3D CNNs learn spatiotemporal filters,two-stream models combine appearance and motion,and video transformers model sequences of tokens. A temporal model still needs scene/subject/source separation. Randomly splitting nearby clips from one recording can leak background and identity. Compare equal sampling budgets and inspect small or short events.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Sample frames according to the duration of the events you need to detect.

<a id="lesson-21-4-part-2"></a>

<p class="lesson-band"><strong>Topic 21.4 / Steps 4–5 · Work it out · Check whether frame sampling can miss a short event</strong></p>

<a id="lesson-21-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Frames0–7. Even samples0,2,4,6. Event only1,3. Event missed.](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Mark an event at frame five. Use this case to check whether frame sampling can miss a short event.

**Worked reasoning.** A sampler that keeps only even-numbered frames misses it entirely. Decide what time resolution the task requires.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>frames</code> | <code>[0, 1, 2, 3, 4, 5, 6, 7]</code> |
| Line 2 · <code>sampled</code> | <code>[0, 2, 4, 6]</code> |
| Terminal · final line | <code>event observed False</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.4.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/04-video/examples/21.4.py`.

```python
frames = list(range(8))
sampled = frames[::2]
event_frames = {1,3}
print(sampled)
print("event observed",bool(set(sampled)&event_frames))
```

Expected output

```text
[0, 2, 4, 6]
event observed False
```

**Read the result.** Sampling frames 0, 2, 4 and 6 skips the event in this clip. An event can be present in the original sequence and absent from every frame selected for inference.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-21-4-part-3"></a>

<p class="lesson-band"><strong>Topic 21.4 / Steps 6–7 · Model and app · Why are two customer calls not automatically video frames?</strong></p>

<a id="lesson-21-4-step-6"></a>

## 6. Show how to apply the concept to a model

Frames need a sampling interval and event identity. Two calls one week apart are separate opportunities, not frames of the same video.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two calls one week apart are separate opportunities, not frames of the same video.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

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

<a id="quiz-21-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Sample starting at frame1 with stride2. Does the event appear? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.4.md) · [Fresh retry](practice/21.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md)

<a id="lesson-21-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Frames need a sampling interval and event identity. Two calls one week apart are separate opportunities, not frames of the same video.

**Check your understanding.** Why are two customer calls not automatically video frames?

**Try it.** A video event occurs only in frame 3. Would selecting frames 0, 2, 4 and 6 show it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-4)

**You’re ready to continue when you can check whether frame sampling can miss a short event** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.4.1 · Analyze Motion in Video](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion). There you will estimate relative motion after accounting for camera movement.

<!-- learning-navigation: start 21.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 11 of 14 in this chapter**
> 📍 Course step 371 of 579 · Current lesson 21.4
>
> **[Next → 21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)**
>
> [← Previous · 21.3.5 Audit region metrics and scene boundaries](../03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-4)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.png)

<!-- learning-navigation: end 21.4 bottom -->
