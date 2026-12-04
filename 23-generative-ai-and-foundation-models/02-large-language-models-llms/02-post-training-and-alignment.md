<!-- node-id: 23.2.2; role: section -->
# Post-Training and Alignment

**By the end of this unit, you can evaluate factual accuracy separately from compliance with a requested format.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.2 Large Language Models (LLMs)](README.md#large-language-models-llms) → 23.2.2 Post-Training and Alignment

**Build on the parent lesson.** [23.2 · Large Language Models (LLMs)](README.md#large-language-models-llms) introduces how to identify when a generated answer requires current application data.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Post-Training and Alignment](#lesson-23-2-2-part-1) · [2. Work it out · Evaluate factual accuracy separately from compliance with a requested format](#lesson-23-2-2-part-2) · [3. Model and app · What feedback would post-training on ranked responses require?](#lesson-23-2-2-part-3) · [Practice and answers](#lesson-23-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 5 of 19 in this chapter**
> 📍 Course step 388 of 579 · Current lesson 23.2.2
>
> **[Next → 23.2.3 Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding)**
>
> [← Previous · 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-2)

<!-- learning-navigation: end 23.2.2 top -->

</details>

<a id="lesson-23-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 23.2.2 / Steps 1–3 · Post-Training and Alignment</strong></p>

<a id="lesson-23-2-2-step-1"></a>

## 1. Introduction: build intuition

An explanation can return perfectly formed JSON while giving the wrong percentage. How can a preference comparison guide an update?

Preference-based post-training needs comparisons or feedback.

<a id="lesson-23-2-2-step-2"></a>

## 2. What it is and why it matters

Two candidate responses receive human preference labels under a rubric. A preference objective can increase the relative log probability of the preferred response compared with a reference policy. Suppose its log ratio gains 0.6 and the other gains 0.1. Their difference gives the direction of preference reinforcement.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use post-training for targeted behavior or preferences and verify factual agreement independently.

<a id="lesson-23-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 23.2.2 / Steps 4–5 · Work it out · Evaluate factual accuracy separately from compliance with a requested format</strong></p>

<a id="lesson-23-2-2-step-4"></a>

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

![changes = [0.6, 0.1] gives 0.5.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-2.png)

Follow the input into the calculation. The difference is a diagnostic margin. Supervised instruction tuning instead scores a supplied target response token by token.

<a id="lesson-23-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An explanation can return perfectly formed JSON while giving the wrong percentage. Use this case to evaluate factual accuracy separately from compliance with a requested format.

**Worked reasoning.** Parse its structure, then compare its fields against the verified response.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>changes</code> | <code>[0.6, 0.1]</code> |
| Line 2 · <code>preferred</code> | <code>0.6</code> |
| Line 2 · <code>other</code> | <code>0.1</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-2.py`. [Open the script](examples/23-2-2.py).

```python
changes = [0.6, 0.1]
preferred,other=changes
print(round(preferred-other,2))
```

Expected output

```text
0.5
```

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

<a id="lesson-23-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 23.2.2 / Steps 6–7 · Model and app · What feedback would post-training on ranked responses require?</strong></p>

<a id="lesson-23-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Preference-based post-training needs comparisons or feedback. A yes-or-no subscription flag is not a preference ranking over responses.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A yes-or-no subscription flag is not a preference ranking over responses.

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

<a id="quiz-23-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `changes` to `[0.2, 0.6]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-2.md) · [Fresh retry](practice/23-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Preference-based post-training needs comparisons or feedback. A yes-or-no subscription flag is not a preference ranking over responses.

**Check your understanding.** What feedback would post-training on ranked responses require?

**Try it.** A model starts following a requested output format more consistently after post-training. What separate check still matters for the call application?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-2-2)

**You’re ready to continue when you can evaluate factual accuracy separately from compliance with a requested format** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.2.3 · Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding). There you will distinguish variation in generated wording from variation in verified facts.

<!-- learning-navigation: start 23.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 5 of 19 in this chapter**
> 📍 Course step 388 of 579 · Current lesson 23.2.2
>
> **[Next → 23.2.3 Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding)**
>
> [← Previous · 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-2.png)

<!-- learning-navigation: end 23.2.2 bottom -->
