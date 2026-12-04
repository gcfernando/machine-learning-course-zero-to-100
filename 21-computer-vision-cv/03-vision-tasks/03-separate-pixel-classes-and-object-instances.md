<!-- node-id: 21.3.3; role: section -->
# Separate pixel classes and object instances

**By the end of this unit, you can distinguish labeling foreground pixels from separating individual objects.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → [21.3 Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) → 21.3.3 Segmentation

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21.3 · Core Vision Tasks](README.md#choose-outputs-for-the-vision-question) introduces how to match a vision question to a class, a box or a pixel mask.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Separate pixel classes and object instances](#lesson-21-3-3-part-1) · [2. Work it out · Distinguish labeling foreground pixels from separating individual objects](#lesson-21-3-3-part-2) · [3. Model and app · Which annotations would distinguish a semantic mask from individual instances?](#lesson-21-3-3-part-3) · [Practice and answers](#lesson-21-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 8 of 14 in this chapter**
> 📍 Course step 368 of 579 · Current lesson 21.3.3
>
> **[Next → 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)**
>
> [← Previous · 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-3)

<!-- learning-navigation: end 21.3.3 top -->

</details>

<a id="lesson-21-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 21.3.3 / Steps 1–3 · Separate pixel classes and object instances</strong></p>

<a id="lesson-21-3-3-step-1"></a>

## 1. Introduction: build intuition

Two touching people can share the same foreground class. How many pixels agree?

Pixel classes and distinct instances require spatial annotations.

<a id="lesson-21-3-3-step-2"></a>

## 2. What it is and why it matters

A target mask has three positive pixels and the predicted mask has two. Both predicted positives are correct. Intersection2,union3 gives IoU2/3. Dice is twice intersection divided by the sum of positive sizes,4/5. Background accuracy can look high when foreground is rare.

Semantic segmentation labels a class per pixel. Instance segmentation separates objects of the same class. Panoptic segmentation combines instance-aware things and region-like stuff. U-Net and DeepLab are semantic architectures; Mask R-CNN supplies instance masks. Promptable systems such as SAM condition masks on prompts,but prompts and selection rules are part of evaluation. Empty-mask conventions and aggregation across images/classes must be declared.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Use instance labels when separate objects matter and pixel classes when shared semantic regions suffice.

<a id="lesson-21-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 21.3.3 / Steps 4–5 · Work it out · Distinguish labeling foreground pixels from separating individual objects</strong></p>

<a id="lesson-21-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![Target positives3. Predicted positives2. Intersection2;union3. IoU.666667;Dice.8.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two touching people can share the same foreground class. Use this case to distinguish labeling foreground pixels from separating individual objects.

**Worked reasoning.** Give their pixels different instance identifiers when the task requires counting or separating them.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>truth</code> | <code>[[True, True], [True, False]]</code> |
| Line 3 · <code>pred</code> | <code>[[True, False], [True, False]]</code> |
| Line 5 · <code>union</code> | <code>3</code> |
| Terminal · final line | <code>0.8</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.3.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.3.py`.

```python
import numpy as np
truth = np.array([[1,1],[1,0]],dtype=bool)
pred = np.array([[1,0],[1,0]],dtype=bool)
intersection = np.logical_and(truth,pred).sum()
union = np.logical_or(truth,pred).sum()
print(round(float(intersection/union),6))
print(round(float(2*intersection/(truth.sum()+pred.sum())),6))
```

Expected output

```text
0.666667
0.8
```

**Read the result.** An intersection of two pixels and a union of three give an intersection-over-union score of 2/3. Dice divides twice the overlap by the sum of the two mask sizes, giving 0.8 for the same masks.

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-21-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 21.3.3 / Steps 6–7 · Model and app · Which annotations would distinguish a semantic mask from individual instances?</strong></p>

<a id="lesson-21-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Pixel classes and distinct instances require spatial annotations. A single binary subscription outcome cannot supervise either task by itself.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A single binary subscription outcome cannot supervise either task by itself.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-21-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set prediction equal to truth. Compute IoU and Dice. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.3.md) · [Fresh retry](practice/21.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-21-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Pixel classes and distinct instances require spatial annotations. A single binary subscription outcome cannot supervise either task by itself.

**Check your understanding.** Which annotations would distinguish a semantic mask from individual instances?

**Try it.** Two touching objects share a semantic foreground class. What extra label is needed to score instance separation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-3-3)

**You’re ready to continue when you can distinguish labeling foreground pixels from separating individual objects** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.3.4 · Other Vision Tasks](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units). There you will calculate a landmark’s localization error from two coordinate offsets.

<!-- learning-navigation: start 21.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 8 of 14 in this chapter**
> 📍 Course step 368 of 579 · Current lesson 21.3.3
>
> **[Next → 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)**
>
> [← Previous · 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-3)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.3.png)

<!-- learning-navigation: end 21.3.3 bottom -->
