<!-- node-id: 23.2.3; role: section -->
# Inference and Decoding
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.2 Large Language Models (LLMs)](README.md#large-language-models-llms) → 23.2.3 Inference and Decoding

<!-- unit-reading-map -->

**In this unit**

[1. Inference and Decoding](#lesson-23-2-3-part-1) · [2. Inference and Decoding](#lesson-23-2-3-part-2) · [3. Would changing sampling temperature change the frozen browser percentage?](#lesson-23-2-3-part-3) · [Practice and answers](#lesson-23-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 6 of 19 in this chapter**
> 📍 Course step 389 of 579 · Current lesson 23.2.3
>
> **[Next → 23.3 Adapting Foundation Models](../03-adapting-foundation-models/README.md#adapting-foundation-models)**
>
> [← Previous · 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-3)

<!-- learning-navigation: end 23.2.3 top -->

</details>

<a id="lesson-23-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 23.2.3 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-23-2-3-step-1"></a>

## 1. Introduction: build intuition

How does temperature change sampling?

Sampling temperature changes token choices in a generator. In the worked program, start with <code>temperature</code> at <code>1</code>. Follow that value to the result in step 5.

<a id="lesson-23-2-3-step-2"></a>

## 2. What it is and why it matters

Two candidate token logits are 0 and log(3). At temperature one their exponentials have ratio 1:3. Dividing logits by a larger temperature flattens the distribution. Apply top-k or nucleus filtering before drawing according to a declared decoding policy.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-2-3-step-3"></a>

## 3. When and where to use it

Choose decoding settings for repeatability or diversity according to what the user-facing result must preserve.

<a id="lesson-23-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 23.2.3 / Steps 4–5 · Inference and Decoding</strong></p>

<a id="lesson-23-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![temperature = 1 gives 0.75.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-3.png)

Follow the input into the calculation. Higher temperature shifts the more likely token closer to one half in this two-token example.

<a id="lesson-23-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 23.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>temperature</code> | <code>1</code> |
| Line 3 · <code>w</code> | <code>3</code> |
| Terminal · final line | <code>0.75</code> |

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-3.py`. [Open the script](examples/23-2-3.py).

```python
temperature = 1
from math import exp,log
w=exp(log(3)/temperature)
print(round(w/(1+w),3))
```

Expected output

```text
0.75
```

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-23-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 23.2.3 / Steps 6–7 · Would changing sampling temperature change the frozen browser percentage?</strong></p>

<a id="lesson-23-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Sampling temperature changes token choices in a generator. It has no role in the deterministic conversion of a saved call score to a percentage.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

It has no role in the deterministic conversion of a saved call score to a percentage.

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

<a id="quiz-23-2-3"></a>

## Practical quiz

> [!TIP]
> Change `temperature` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-3.md) · [Fresh retry](practice/23-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Sampling temperature changes token choices in a generator. It has no role in the deterministic conversion of a saved call score to a percentage.

**Check your understanding.** Would changing sampling temperature change the frozen browser percentage?

**Try it.** Two decoded explanations use different wording for the same call. Which response properties must stay consistent?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-2-3)

**Continue.** [23.3 · Adapting Foundation Models](../03-adapting-foundation-models/README.md#adapting-foundation-models). Adapting a model creates a new version whose capabilities need evaluation. Keep the approved call artifact available for a matched comparison.

<!-- learning-navigation: start 23.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 6 of 19 in this chapter**
> 📍 Course step 389 of 579 · Current lesson 23.2.3
>
> **[Next → 23.3 Adapting Foundation Models](../03-adapting-foundation-models/README.md#adapting-foundation-models)**
>
> [← Previous · 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-3)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-3.png)

<!-- learning-navigation: end 23.2.3 bottom -->
