<!-- node-id: 21.6; role: topic -->
# Preserve preprocessing through deployment

**By the end of this unit, you can preserve training-time pixel preprocessing when serving an exported model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [21 Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) → 21.6 Deploying Vision Models

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [21 · Computer Vision (CV)](../README.md#computer-vision-from-pixels-to-deployment-contracts) introduces how to identify what an image model needs beyond the call form’s two inputs.

**Before you start.** A pixel is one measurement location in an image. An annotation is a reference label such as an object name or a marked region. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Preserve preprocessing through deployment](#lesson-21-6-part-1) · [2. Work it out · Preserve training-time pixel preprocessing when serving an exported model](#lesson-21-6-part-2) · [3. Model and app · Which vision preprocessing details must survive a model reload?](#lesson-21-6-part-3) · [Practice and answers](#lesson-21-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 21.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 14 of 14 in this chapter**
> 📍 Course step 374 of 579 · Current lesson 21.6
>
> **[Next → 22 Recommender systems](../../22-recommender-systems/README.md#recommender-systems)**
>
> [← Previous · 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-6)

<!-- learning-navigation: end 21.6 top -->

</details>

<a id="lesson-21-6-part-1"></a>

<p class="lesson-band"><strong>Topic 21.6 / Steps 1–3 · Preserve preprocessing through deployment</strong></p>

<a id="lesson-21-6-step-1"></a>

## 1. Introduction: build intuition

If training used raw bytes divided by 255, a white pixel reached the model as one. Will the edge model see the same tensor?

A vision model would need its resize, normalization and channel conventions frozen.

<a id="lesson-21-6-step-2"></a>

## 2. What it is and why it matters

A uint8 pixel128 becomes128/255 before inference. Quantization maps floating values to a bounded integer range using a scale and zero point. Pruning removes selected weights or structures. Both can change accuracy,calibration and hardware latency. Measure on the target device rather than inferring speed from file size.

ONNX Runtime,TensorRT,LiteRT and Core ML provide different deployment environments. Record export opset,runtime,layout,dtype,label map and preprocessing version. Compare trusted exported outputs with the original on representative and invalid inputs. A small input contract check below illustrates the first boundary before an actual runtime export.

**In the shared project.** Computer vision learns from images or video. A pixel is a measurement at one location. An annotation is a reference answer, such as an image label or an outline, used to train or assess a vision system.

<a id="lesson-21-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use image methods when matching pictures and annotations exist. The call form’s channel name does not supply image pixels.

Persist decoding, resizing, pixel order and scaling with the deployed vision model.

<a id="lesson-21-6-part-2"></a>

<p class="lesson-band"><strong>Topic 21.6 / Steps 4–5 · Work it out · Preserve training-time pixel preprocessing when serving an exported model</strong></p>

<a id="lesson-21-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Pixel128uint8. Normalize128/255. Quantize with scale1/255. Reload value.501961 within tolerance.](../../assets/figures/21-computer-vision-cv/06-deployment/figures/21.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-21-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If training used raw bytes divided by 255, a white pixel reached the model as one. Use this case to preserve training-time pixel preprocessing when serving an exported model.

**Worked reasoning.** Apply the same division to a new white pixel before comparing outputs.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 21.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>pixel</code> | <code>[128]</code> |
| Line 3 · <code>normalized</code> | <code>[0.501961]</code> |
| Line 6 · <code>restored</code> | <code>[0.501961]</code> |
| Terminal · final line | <code>[128] [0.501961]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.6.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/06-deployment/examples/21.6.py`.

```python
import numpy as np
pixel = np.array([128],dtype=np.uint8)
normalized = pixel.astype(np.float32)/255
scale, zero_point = 1/255,0
quantized = np.clip(np.round(normalized/scale)+zero_point,0,255).astype(np.uint8)
restored = (quantized.astype(float)-zero_point)*scale
print(quantized.tolist(),np.round(restored,6).tolist())
assert np.allclose(restored,normalized,atol=1/255)
```

Expected output

```text
[128] [0.501961]
```

**Read the result.** The stored pixel value 128 becomes about 0.501961 after division by 255. A deployed model trained on the second scale must receive that transformation exactly once.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-21-6-part-3"></a>

<p class="lesson-band"><strong>Topic 21.6 / Steps 6–7 · Model and app · Which vision preprocessing details must survive a model reload?</strong></p>

<a id="lesson-21-6-step-6"></a>

## 6. Show how to apply the concept to a model

A vision model would need its resize, normalization and channel conventions frozen. Check the corresponding saved order in the tabular model.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-21-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check the corresponding saved order in the tabular model.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-21-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use pixel64. Report quantized and restored values with the same contract. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.6.md) · [Fresh retry](practice/21.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections



[Advanced practical application](../edge-export-lab.md). Export a fitted classifier to ONNX andmeasure a trusted CPU reload.

<a id="lesson-21-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A vision model would need its resize, normalization and channel conventions frozen. Check the corresponding saved order in the tabular model.

**Check your understanding.** Which vision preprocessing details must survive a model reload?

**Try it.** A model fitted on pixel values from zero to one receives raw value 255. What should the deployment pipeline do?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-21-6)

**You’re ready to continue when you can preserve training-time pixel preprocessing when serving an exported model** on the closing exercise and explain how you checked your answer.

**Next unit.** [22 · Recommender Systems](../../22-recommender-systems/README.md#recommender-systems). There you will distinguish no recorded interaction from a recorded rejection.

<!-- learning-navigation: start 21.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 14 of 14 in this chapter**
> 📍 Course step 374 of 579 · Current lesson 21.6
>
> **[Next → 22 Recommender systems](../../22-recommender-systems/README.md#recommender-systems)**
>
> [← Previous · 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-6)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/06-deployment/figures/21.6.png)

<!-- learning-navigation: end 21.6 bottom -->
