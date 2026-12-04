<!-- node-id: 23.8; role: topic -->
# Risks and Responsible Use

**By the end of this unit, you can describe a probability without turning it into a guarantee.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.8 Risks and Responsible Use

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Risks and Responsible Use](#lesson-23-8-part-1) · [2. Work it out · Describe a probability without turning it into a guarantee](#lesson-23-8-part-2) · [3. Model and app · Can the seven-day label justify a generated claim about why a customer acted?](#lesson-23-8-part-3) · [Practice and answers](#lesson-23-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 19 of 19 in this chapter**
> 📍 Course step 402 of 579 · Current lesson 23.8
>
> **[Next → 24 Reinforcement Learning](../../24-reinforcement-learning/README.md#reinforcement-learning)**
>
> [← Previous · 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-8)

<!-- learning-navigation: end 23.8 top -->

</details>

<a id="lesson-23-8-part-1"></a>

<p class="lesson-band"><strong>Topic 23.8 / Steps 1–3 · Risks and Responsible Use</strong></p>

<a id="lesson-23-8-step-1"></a>

## 1. Introduction: build intuition

A verified chance of 0.33 means the demo estimates about 33%, not certainty for that individual. When should the assistant abstain?

Constrain generated explanations to recorded, necessary fields.

<a id="lesson-23-8-step-2"></a>

## 2. What it is and why it matters

The project requires a cited, verified return-policy record before answering. A scoring rubric separately checks presence of evidence and whether its content supports the answer. When either check fails, the permitted outcome is to abstain and request a policy review.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Ground high-consequence wording in the verified response and make uncertainty visible to the reader.

<a id="lesson-23-8-part-2"></a>

<p class="lesson-band"><strong>Topic 23.8 / Steps 4–5 · Work it out · Describe a probability without turning it into a guarantee</strong></p>

<a id="lesson-23-8-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![checks = [True, True] gives answer.](../../assets/figures/23-generative-ai-and-foundation-models/08-risks-and-responsible-use/figures/23-8.png)

Follow the input into the calculation. Data-source permissions, private information, model limitations and retention requirements remain operational responsibilities.

<a id="lesson-23-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A verified chance of 0.33 means the demo estimates about 33%, not certainty for that individual. Use this case to describe a probability without turning it into a guarantee.

**Worked reasoning.** Keep the event and seven-day window visible in the sentence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.8.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>checks</code> | <code>[True, True]</code> |
| Terminal · final line | <code>answer</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/08-risks-and-responsible-use/examples/23-8.py`. [Open the script](examples/23-8.py).

```python
checks = [True, True]
print('answer' if all(checks) else 'abstain')
```

Expected output

```text
answer
```

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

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

</details>

<a id="lesson-23-8-part-3"></a>

<p class="lesson-band"><strong>Topic 23.8 / Steps 6–7 · Model and app · Can the seven-day label justify a generated claim about why a customer acted?</strong></p>

<a id="lesson-23-8-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Constrain generated explanations to recorded, necessary fields. A call outcome alone provides no evidence about the customer's motives.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

A call outcome alone provides no evidence about the customer's motives.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-23-8"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `checks` to `[True, False]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-8.md) · [Fresh retry](practice/23-8.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-23-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Constrain generated explanations to recorded, necessary fields. A call outcome alone provides no evidence about the customer's motives.

**Check your understanding.** Can the seven-day label justify a generated claim about why a customer acted?

**Try it.** A generated sentence claims the customer will definitely subscribe. How should it describe the demo result instead?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-8)

**You’re ready to continue when you can describe a probability without turning it into a guarantee** on the closing exercise and explain how you checked your answer.

**Next unit.** [24 · Reinforcement Learning](../../24-reinforcement-learning/README.md#reinforcement-learning). There you will identify which action outcomes a historical contact table cannot show.

<!-- learning-navigation: start 23.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 19 of 19 in this chapter**
> 📍 Course step 402 of 579 · Current lesson 23.8
>
> **[Next → 24 Reinforcement Learning](../../24-reinforcement-learning/README.md#reinforcement-learning)**
>
> [← Previous · 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-8)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/08-risks-and-responsible-use/figures/23-8.png)

<!-- learning-navigation: end 23.8 bottom -->
