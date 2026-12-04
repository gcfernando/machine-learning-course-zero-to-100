<!-- node-id: 23.3.2; role: section -->
# Fine-Tuning

**By the end of this unit, you can decide when fine-tuning is worthwhile and when to look up a changing fact.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.3 Adapting Foundation Models](README.md#adapting-foundation-models) → 23.3.2 Fine-Tuning

**Build on the parent lesson.** [23.3 · Adapting Foundation Models](README.md#adapting-foundation-models) introduces how to choose how to keep a generated explanation current when model facts change.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Fine-Tuning](#lesson-23-3-2-part-1) · [2. Work it out · Decide when fine-tuning is worthwhile and when to look up a changing fact](#lesson-23-3-2-part-2) · [3. Model and app · Which customers should be excluded from a fine-tuning set?](#lesson-23-3-2-part-3) · [Practice and answers](#lesson-23-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 9 of 19 in this chapter**
> 📍 Course step 392 of 579 · Current lesson 23.3.2
>
> **[Next → 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)**
>
> [← Previous · 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-2)

<!-- learning-navigation: end 23.3.2 top -->

</details>

<a id="lesson-23-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 23.3.2 / Steps 1–3 · Fine-Tuning</strong></p>

<a id="lesson-23-3-2-step-1"></a>

## 1. Introduction: build intuition

A stable response style can be learned from examples. What does one low-rank weight update do?

Fine-tuning must exclude the customers used to evaluate the adapted model.

<a id="lesson-23-3-2-step-2"></a>

## 2. What it is and why it matters

Use a two-coordinate row vector with a frozen weight and one trainable direction. For a rank-one update, first take the inner product of the input and direction [1,−1], then multiply by the output factor two. Equal input coordinates cancel in this update.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Consider fine-tuning for repeated behavior failures after a suitable baseline and separate evaluation exist.

<a id="lesson-23-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 23.3.2 / Steps 4–5 · Work it out · Decide when fine-tuning is worthwhile and when to look up a changing fact</strong></p>

<a id="lesson-23-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![inputs = [3, 1] gives 4.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-2.png)

Follow the input into the calculation. This is the additive contribution to the frozen prediction. Validate the adapted model on held-out examples.

<a id="lesson-23-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A stable response style can be learned from examples. Use this case to decide when fine-tuning is worthwhile and when to look up a changing fact.

**Worked reasoning.** A version number that changes each release is better read from the current service record.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>inputs</code> | <code>[3, 1]</code> |
| Terminal · final line | <code>4</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-2.py`. [Open the script](examples/23-3-2.py).

```python
inputs = [3, 1]
print(2*(inputs[0]-inputs[1]))
```

Expected output

```text
4
```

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

<a id="lesson-23-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 23.3.2 / Steps 6–7 · Model and app · Which customers should be excluded from a fine-tuning set?</strong></p>

<a id="lesson-23-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Fine-tuning must exclude the customers used to evaluate the adapted model. Decide on the split before making training examples.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Decide on the split before making training examples.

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

<a id="quiz-23-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `inputs` to `[1, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-2.md) · [Fresh retry](practice/23-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fine-tuning must exclude the customers used to evaluate the adapted model. Decide on the split before making training examples.

**Check your understanding.** Which customers should be excluded from a fine-tuning set?

**Try it.** Should changing the approved subscription model version require fine-tuning a language model solely to repeat that version?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3-2)

**You’re ready to continue when you can decide when fine-tuning is worthwhile and when to look up a changing fact** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.3.3 · Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag). There you will resolve a mismatch between retrieved documentation and a live prediction.

<!-- learning-navigation: start 23.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 9 of 19 in this chapter**
> 📍 Course step 392 of 579 · Current lesson 23.3.2
>
> **[Next → 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)**
>
> [← Previous · 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-2.png)

<!-- learning-navigation: end 23.3.2 bottom -->
