<!-- node-id: 23.2.1; role: section -->
# Architecture and Pre-Training

**By the end of this unit, you can construct the target for one next-token prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.2 Large Language Models (LLMs)](README.md#large-language-models-llms) → 23.2.1 Architecture and Pre-Training

**Build on the parent lesson.** [23.2 · Large Language Models (LLMs)](README.md#large-language-models-llms) introduces how to identify when a generated answer requires current application data.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Architecture and Pre-Training](#lesson-23-2-1-part-1) · [2. Work it out · Construct the target for one next-token prediction](#lesson-23-2-1-part-2) · [3. Model and app · Why is an attention mask relevant to a next-token pretraining target?](#lesson-23-2-1-part-3) · [Practice and answers](#lesson-23-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 4 of 19 in this chapter**
> 📍 Course step 387 of 579 · Current lesson 23.2.1
>
> **[Next → 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)**
>
> [← Previous · 23.2 Large Language Models (LLMs)](README.md#large-language-models-llms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-1)

<!-- learning-navigation: end 23.2.1 top -->

</details>

<a id="lesson-23-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 23.2.1 / Steps 1–3 · Architecture and Pre-Training</strong></p>

<a id="lesson-23-2-1-step-1"></a>

## 1. Introduction: build intuition

Write “will call today” on three cards. Which earlier positions may influence the next token?

Pretraining a next-token model shifts the text target one position ahead and masks the future.

<a id="lesson-23-2-1-step-2"></a>

## 2. What it is and why it matters

In a causal decoder, position i has access to positions through i. When predicting the following token at index two, indices zero, one and two can contribute. Attention weights depend on query-key similarity, while values carry the mixed information. Position encodings distinguish order.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use next-token pretraining when the training signal comes from the sequence itself.

<a id="lesson-23-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 23.2.1 / Steps 4–5 · Work it out · Construct the target for one next-token prediction</strong></p>

<a id="lesson-23-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![position = 2 gives [0, 1, 2].](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-1.png)

Follow the input into the calculation. A future answer token exposed during pretraining would let the network copy the target.

<a id="lesson-23-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write “will call today” on three cards. Use this case to construct the target for one next-token prediction.

**Worked reasoning.** After the prefix “will,” the next observed token is “call.” Slide the boundary one place to make the next training example.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>position</code> | <code>2</code> |
| Terminal · final line | <code>[0, 1, 2]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-1.py`. [Open the script](examples/23-2-1.py).

```python
position = 2
print(list(range(position+1)))
```

Expected output

```text
[0, 1, 2]
```

**Positional representations.** A model needs information that distinguishes “dog follows cat” from “cat follows dog.” Absolute position embeddings or relative position schemes supply ordering information to the attention calculation.

**Transformer blocks.** A typical block combines an attention operation and a feed-forward operation with residual connections and normalization. A token mixes information from allowed positions, then transforms its representation within that position.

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

<a id="lesson-23-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 23.2.1 / Steps 6–7 · Model and app · Why is an attention mask relevant to a next-token pretraining target?</strong></p>

<a id="lesson-23-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A causal attention mask keeps each position from reading the token it is being trained to predict or later tokens. In the call task a corresponding time check excludes duration, which arrives after prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The analogous call boundary excludes post-call duration.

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

<a id="quiz-23-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `position` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-1.md) · [Fresh retry](practice/23-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Pretraining a next-token model shifts the text target one position ahead and masks the future. The analogous call boundary excludes post-call duration.

**Check your understanding.** Why is an attention mask relevant to a next-token pretraining target?

**Try it.** When pretraining a next-token model on a sequence, what plays the role of the target at each position?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-2-1)

**You’re ready to continue when you can construct the target for one next-token prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.2.2 · Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment). There you will evaluate factual accuracy separately from compliance with a requested format.

<!-- learning-navigation: start 23.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 4 of 19 in this chapter**
> 📍 Course step 387 of 579 · Current lesson 23.2.1
>
> **[Next → 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)**
>
> [← Previous · 23.2 Large Language Models (LLMs)](README.md#large-language-models-llms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-1.png)

<!-- learning-navigation: end 23.2.1 bottom -->
