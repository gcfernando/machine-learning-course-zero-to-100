<!-- node-id: 21.5; role: topic -->
# Inspect image-text similarity and grounding

**By the end of this unit, you can test whether a model uses the relationship between an image and its caption.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.5 Multimodal Vision

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect image-text similarity and grounding](#lesson-21-5-part-1) · [2. Work it out · Test whether a model uses the relationship between an image and its caption](#lesson-21-5-part-2) · [3. Model and app · What evidence would a grounded image-text result require beyond a shared ID?](#lesson-21-5-part-3) · [Practice and answers](#lesson-21-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 13 of 14 in this chapter**
> 📍 Course step 373 of 579 · Current lesson 21.5
>
> **[Next → 21.6 Preserve preprocessing through deployment](../06-deployment/README.md#preserve-preprocessing-through-deployment)**
>
> [← Previous · 21.4.1 Distinguish object motion from camera motion](../04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-5)

<!-- learning-navigation: end 21.5 top -->

</details>

<a id="lesson-21-5-part-1"></a>

<p class="lesson-band"><strong>Topic 21.5 / Steps 1–3 · Inspect image-text similarity and grounding</strong></p>

<a id="lesson-21-5-step-1"></a>

## 1. Introduction: build intuition

Hold one picture fixed and swap its caption for an unrelated one. Which caption matches an image representation?

A call ID retrieves a known event exactly.

<a id="lesson-21-5-step-2"></a>

## 2. What it is and why it matters

A two-coordinate image vector[1,0] aligns with a caption vector[1,0] and is perpendicular to[0,1]. Cosine similarity compares normalized direction. CLIP-style training aligns image-text pairs using contrastive objectives. Image captioning generates text; visual question answering conditions on an image and a question.

A high embedding similarity alone does not establish a caption's factual accuracy or object location. Evaluate grounding,small objects,counting,negation and out-of-domain images with appropriate references. Generation also needs licenses,content controls and held-out comparisons. The vector toy explains one matching score and claims no language or visual understanding capability.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Use image–text similarity for retrieval and region-level evidence for claims about specific objects.

<a id="lesson-21-5-part-2"></a>

<p class="lesson-band"><strong>Topic 21.5 / Steps 4–5 · Work it out · Test whether a model uses the relationship between an image and its caption</strong></p>

<a id="lesson-21-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![Image vector[1,0]. Caption0[1,0]. Caption1[0,1]. Cosine similarities1,0.](../../assets/figures/21-computer-vision-cv/05-multimodal/figures/21.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Hold one picture fixed and swap its caption for an unrelated one. Use this case to test whether a model uses the relationship between an image and its caption.

**Worked reasoning.** A useful pairing score should distinguish the matches across a suitable set of such cases.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>image</code> | <code>[1, 0]</code> |
| Line 3 · <code>captions</code> | <code>[[1, 0], [0, 1]]</code> |
| Line 4 · <code>similarities</code> | <code>[1, 0]</code> |
| Terminal · final line | <code>0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.5.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/05-multimodal/examples/21.5.py`.

```python
import numpy as np
image = np.array([1.,0.])
captions = np.array([[1.,0.],[0.,1.]])
similarities = captions @ image / (np.linalg.norm(captions,axis=1)*np.linalg.norm(image))
print(similarities.tolist())
print(int(np.argmax(similarities)))
```

Expected output

```text
[1.0, 0.0]
0
```

**Read the result.** The first similarity is larger, so the chosen index is 0. Selecting a matching description says nothing about which pixels support the match.

<details markdown="1"><summary>Shared project comparison · retrieval</summary>

**Hand check on the call records.** Build a lookup with call_id as its key. Looking up call-0-01-0 returns email. Looking up the customer's ID in a customer-to-events index yields both event IDs. An invented missing ID matches zero records.

From the course folder run `python projects/pre-call/course_cases.py retrieval`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (retrieval)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    by_event = {r["call_id"]: r for r in train}
    row = by_event["call-0-01-0"]
    print(row["channel"], [r["call_id"] for r in train if r["customer_id"] == row["customer_id"]])

</details>

<a id="lesson-21-5-part-3"></a>

<p class="lesson-band"><strong>Topic 21.5 / Steps 6–7 · Model and app · What evidence would a grounded image-text result require beyond a shared ID?</strong></p>

<a id="lesson-21-5-step-6"></a>

## 6. Show how to apply the concept to a model

A call ID retrieves a known event exactly. Grounding an image-text result additionally needs an actual image and support for the textual claim.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Grounding an image-text result additionally needs an actual image and support for the textual claim.

The form estimates a new event using two features. A historical lookup would require the event ID; identical features can refer to several events.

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

<a id="quiz-21-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use image[0,1]. Which caption index wins? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.5.md) · [Fresh retry](practice/21.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-21-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A call ID retrieves a known event exactly. Grounding an image-text result additionally needs an actual image and support for the textual claim.

**Check your understanding.** What evidence would a grounded image-text result require beyond a shared ID?

**Try it.** A picture receives a high score for a matching caption. What additional evidence would support a claim about a particular image region?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-5)

**You’re ready to continue when you can test whether a model uses the relationship between an image and its caption** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.6 · Deploying Vision Models](../06-deployment/README.md#preserve-preprocessing-through-deployment). There you will preserve training-time pixel preprocessing when serving an exported model.

<!-- learning-navigation: start 21.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 13 of 14 in this chapter**
> 📍 Course step 373 of 579 · Current lesson 21.5
>
> **[Next → 21.6 Preserve preprocessing through deployment](../06-deployment/README.md#preserve-preprocessing-through-deployment)**
>
> [← Previous · 21.4.1 Distinguish object motion from camera motion](../04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-5)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/05-multimodal/figures/21.5.png)

<!-- learning-navigation: end 21.5 bottom -->
