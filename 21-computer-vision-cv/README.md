<!-- node-id: 21; role: chapter -->
# Computer vision from pixels to deployment contracts

**By the end of this unit, you can identify what an image model needs beyond the call form’s two inputs.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 21.1 | Topic | [Read pixels and channels before choosing features](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features) |
| 21.2 | Topic | [Transform images and annotations together](02-preprocessing/README.md#transform-images-and-annotations-together) |
| 21.3 | Topic | [Choose outputs for the vision question](03-vision-tasks/README.md#choose-outputs-for-the-vision-question) |
| 21.4 | Topic | [Sample video with a temporal question](04-video/README.md#sample-video-with-a-temporal-question) |
| 21.5 | Topic | [Inspect image-text similarity and grounding](05-multimodal/README.md#inspect-image-text-similarity-and-grounding) |
| 21.6 | Topic | [Preserve preprocessing through deployment](06-deployment/README.md#preserve-preprocessing-through-deployment) |

[Companion files, figures and worked solutions](../docs/companion-files/21.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Computer vision from pixels to deployment contracts](#lesson-21-part-1) · [2. Work it out · Identify what an image model needs beyond the call form’s two inputs](#lesson-21-part-2) · [3. Model and app · What additional evidence would turn a tabular call record into a vision example?](#lesson-21-part-3) · [Practice and answers](#lesson-21-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 1 of 14 in this chapter**
> 📍 Course step 361 of 579 · Current chapter overview 21
>
> **[Next → 21.1 Read pixels and channels before choosing features](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)**
>
> [← Previous · 20.8 Choose a library by its task and artifact contract](../20-natural-language-processing-nlp/08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 21 top -->

</details>

<a id="lesson-21-part-1"></a>

<p class="lesson-band"><strong>Chapter 21 / Steps 1–3 · Computer vision from pixels to deployment contracts</strong></p>

<a id="lesson-21-step-1"></a>

## 1. Introduction: build intuition

A chart can show a contact as a colored dot, yet the original call record contains no picture. Which operations would require actual pixels?

Can a screen color used to display the phone category provide an image for a vision model?

<a id="lesson-21-step-2"></a>

## 2. What it is and why it matters

Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

**Chapter guide and learning sequence**

> [!NOTE]
> What does an image contain,and what output does the application need? Begin with the [array and table introduction](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/README.md),[split boundaries](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [loss/linear-algebra foundations](../02-mathematical-foundations/README.md). Every default demo uses synthetic arrays on CPU. Install numpy==2.2.3 and Pillow==11.1.0; pretrained downloads are optional later specialization work.

1. [Read image numbers](01-image-fundamentals/README.md)
2. [Preprocess and transform annotations](02-preprocessing/README.md)
3. [Choose and evaluate the task](03-vision-tasks/README.md)
4. [Understand sampled video and motion](04-video/README.md)
5. [Compare image/text representations](05-multimodal/README.md)
6. [Preserve the deployed input contract](06-deployment/README.md)

Thirteen instructional units have distinct examples,diagrams,code,practical tasks,keys and retries. Study estimate is four to six hours. At the chapter checkpoint,flip a box correctly,calculate IoU and Dice by hand,keep source scenes disjoint and verify a dtype/layout/preprocessing contract. Reattempt the fresh cases tomorrow,including an empty mask and tied similarities.

[Sources](sources.md) · [Review and scope](review.md) · [Home](../README.md)

## Advanced application evidence

[A fitted synthetic image classifier exports to ONNX,reloads onCPU,passes probability/label parity andinvalid-input recovery,andrecords measured latency.](edge-export-lab.md) The companion records exact dependencies,commands,outputs,practical tasks andremaining limits.

<a id="lesson-21-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Use vision models for pixel or video observations with labels and units appropriate to the task.

A caller can tell you the channel without giving you a picture.

Use the worked miniature below when you need the technique's original input type. In the shared application, first check whether the required measurements exist.

<a id="lesson-21-part-2"></a>

<p class="lesson-band"><strong>Chapter 21 / Steps 4–5 · Work it out · Identify what an image model needs beyond the call form’s two inputs</strong></p>

<a id="lesson-21-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-21-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** To classify a photograph you need pixel values and a reference answer for the task. Use this case to identify what an image model needs beyond the call form’s two inputs.

**Worked reasoning.** The existing call form supplies a count and a channel, neither of which holds the picture.

**Work it through on paper.** The color belongs to the interface. The training row contains a category, not a grid of pixel measurements. Use the pixel miniature to practice image operations and retain the channel contract for the call model.

**Manual calculation or check.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../projects/pre-call/course_cases.py)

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

<a id="lesson-21-part-3"></a>

<p class="lesson-band"><strong>Chapter 21 / Steps 6–7 · Model and app · What additional evidence would turn a tabular call record into a vision example?</strong></p>

<a id="lesson-21-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A caller can tell you the channel without giving you a picture. Identify the measured input before choosing a vision method.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-step-7"></a>

## 7. Show the complete client-application-to-model flow

Identify the measured input before choosing a vision method.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-21-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A caller can tell you the channel without giving you a picture. Identify the measured input before choosing a vision method.

**Check your understanding.** What additional evidence would turn a tabular call record into a vision example?

**Try it.** A caller submits a photograph to the pre-call API. Which data and interface changes would a genuine image task need?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-21)

**You’re ready to continue when you can identify what an image model needs beyond the call form’s two inputs** on the closing exercise and explain how you checked your answer.

**Next unit.** [21.1 · Image Fundamentals](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features). There you will count pixel measurements from height, width and number of channels.

<!-- learning-navigation: start 21 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 1 of 14 in this chapter**
> 📍 Course step 361 of 579 · Current chapter overview 21
>
> **[Next → 21.1 Read pixels and channels before choosing features](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)**
>
> [← Previous · 20.8 Choose a library by its task and artifact contract](../20-natural-language-processing-nlp/08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 21 bottom -->
