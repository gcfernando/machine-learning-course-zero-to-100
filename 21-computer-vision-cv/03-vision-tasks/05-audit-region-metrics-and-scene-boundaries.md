<!-- node-id: 21.3.5; role: section -->
# Audit region metrics and scene boundaries

**By the end of this unit, you can test a region prediction on genuinely held-out scenes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.3 Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) → 21.3.5 Verify Region Metrics and Data Boundaries

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.3 · Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) introduces how to match a vision question to a class, a box or a pixel mask.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Audit region metrics and scene boundaries](#lesson-21-3-5-part-1) · [2. Work it out · Test a region prediction on genuinely held-out scenes](#lesson-21-3-5-part-2) · [3. Model and app · What relationship can make adjacent images unsafe to split at random?](#lesson-21-3-5-part-3) · [Practice and answers](#lesson-21-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 10 of 14 in this chapter**
> 📍 Course step 370 of 579 · Current lesson 21.3.5
>
> **[Next → 21.4 Sample video with a temporal question](../04-video/README.md#sample-video-with-a-temporal-question)**
>
> [← Previous · 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-5)

<!-- learning-navigation: end 21.3.5 top -->

</details>

<a id="lesson-21-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 21.3.5 / Steps 1–3 · Audit region metrics and scene boundaries</strong></p>

<a id="lesson-21-3-5-step-1"></a>

## 1. Introduction: build intuition

Near-identical frames from one scene can share objects and background. Can average IoU hide a small object failure?

Adjacent images from one scene should stay together when the goal is transfer to new scenes, just as paired calls stay in a customer group.

<a id="lesson-21-3-5-step-2"></a>

## 2. What it is and why it matters

Two scenes have IoUs1 and.1. Their macro mean is.55,but the second scene needs review. A pooled pixel metric can be dominated by a larger object. Missing ground-truth boxes can make a correct detection appear false-positive; an annotation mistake can distort every metric.

Split by scene,person or original video according to deployment. Derived crops and adjacent frames stay with their source group. Report object size,support and missing-label coverage. The example verifies grouping before computing an unweighted scene average. A final metric requires a declared matching,threshold and aggregation convention.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Report difficult regions and separate scenes when repeated scenery could inflate evaluation.

<a id="lesson-21-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 21.3.5 / Steps 4–5 · Work it out · Test a region prediction on genuinely held-out scenes</strong></p>

<a id="lesson-21-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Train scenesA,B. Final sceneC. SceneIoUs1,.1. Mean.55 hides minimum.1.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Near-identical frames from one scene can share objects and background. Use this case to test a region prediction on genuinely held-out scenes.

**Worked reasoning.** Keep the scene together before using overlap scores to judge performance on new scenes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>ious</code> | <code>[1, 0.1]</code> |
| Terminal · final line | <code>0.55 0.1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.5.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.5.py`.

```python
train_scenes = {"scene-A","scene-B"}
final_scenes = {"scene-C"}
assert train_scenes.isdisjoint(final_scenes)
ious = [1.,.1]
print(sum(ious)/len(ious),min(ious))
```

Expected output

```text
0.55 0.1
```

**Read the result.** Overlaps of 1.0 and 0.1 average to 0.55. Looking at the smaller overlap reveals the badly localized region that the average conceals.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-21-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 21.3.5 / Steps 6–7 · Model and app · What relationship can make adjacent images unsafe to split at random?</strong></p>

<a id="lesson-21-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Adjacent images from one scene should stay together when the goal is transfer to new scenes, just as paired calls stay in a customer group.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Adjacent images from one scene should stay together when the goal is transfer to new scenes, just as paired calls stay in a customer group.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-21-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add scene-B to final scenes. What fails before any score is interpreted? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.5.md) · [Fresh retry](practice/21.3.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Adjacent images from one scene should stay together when the goal is transfer to new scenes, just as paired calls stay in a customer group.

**Check your understanding.** What relationship can make adjacent images unsafe to split at random?

**Try it.** Images of the same scene appear in training and evaluation. Why could a high region score be misleading?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3-5)

**You’re ready to continue when you can test a region prediction on genuinely held-out scenes** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.4 · Video Understanding](../04-video/README.md#sample-video-with-a-temporal-question). There you will check whether frame sampling can miss a short event.

<!-- learning-navigation: start 21.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 10 of 14 in this chapter**
> 📍 Course step 370 of 579 · Current lesson 21.3.5
>
> **[Next → 21.4 Sample video with a temporal question](../04-video/README.md#sample-video-with-a-temporal-question)**
>
> [← Previous · 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-5)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.5.png)

<!-- learning-navigation: end 21.3.5 bottom -->
