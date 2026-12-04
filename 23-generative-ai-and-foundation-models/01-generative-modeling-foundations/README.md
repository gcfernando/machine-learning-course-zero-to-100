<!-- node-id: 23.1; role: topic -->
# Generative Modeling Foundations

**By the end of this unit, you can distinguish plausible generated examples from independent evidence of performance.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.1 Generative Modeling Foundations

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Generative Modeling Foundations](#lesson-23-1-part-1) · [2. Work it out · Distinguish plausible generated examples from independent evidence of performance](#lesson-23-1-part-2) · [3. Model and app · How does generating tokens differ from returning the seven-day subscription probability?](#lesson-23-1-part-3) · [Practice and answers](#lesson-23-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 2 of 19 in this chapter**
> 📍 Course step 385 of 579 · Current lesson 23.1
>
> **[Next → 23.2 Large Language Models (LLMs)](../02-large-language-models-llms/README.md#large-language-models-llms)**
>
> [← Previous · 23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-1)

<!-- learning-navigation: end 23.1 top -->

</details>

<a id="lesson-23-1-part-1"></a>

<p class="lesson-band"><strong>Topic 23.1 / Steps 1–3 · Generative Modeling Foundations</strong></p>

<a id="lesson-23-1-step-1"></a>

## 1. Introduction: build intuition

A generator can produce convincing fictional records. How likely is an entire generated sequence?

Generating a sequence samples successive choices.

<a id="lesson-23-1-step-2"></a>

## 2. What it is and why it matters

An autoregressive model assigns successive conditional probabilities. If the first token has probability one half and the second has probability one quarter given the first, the sequence probability is one eighth. Different histories can change the next-token distribution.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Evaluate a generator’s fidelity and coverage before reusing its samples for a prediction problem.

<a id="lesson-23-1-part-2"></a>

<p class="lesson-band"><strong>Topic 23.1 / Steps 4–5 · Work it out · Distinguish plausible generated examples from independent evidence of performance</strong></p>

<a id="lesson-23-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![steps = [0.5, 0.25] gives 0.125.](../../assets/figures/23-generative-ai-and-foundation-models/01-generative-modeling-foundations/figures/23-1.png)

Follow the input into the calculation. Multiply conditional probabilities in order. A generative model can sample outputs; a classifier can instead return a label for a supplied input.

<a id="lesson-23-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A generator can produce convincing fictional records. Use this case to distinguish plausible generated examples from independent evidence of performance.

**Worked reasoning.** To test real predictions, compare them with outcomes from the relevant users and time period.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>steps</code> | <code>[0.5, 0.25]</code> |
| Terminal · final line | <code>0.125</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/01-generative-modeling-foundations/examples/23-1.py`. [Open the script](examples/23-1.py).

```python
steps = [0.5, 0.25]
from math import prod
print(prod(steps))
```

Expected output

```text
0.125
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

<a id="lesson-23-1-part-3"></a>

<p class="lesson-band"><strong>Topic 23.1 / Steps 6–7 · Model and app · How does generating tokens differ from returning the seven-day subscription probability?</strong></p>

<a id="lesson-23-1-step-6"></a>

## 6. Show how to apply the concept to a model

Generating a sequence samples successive choices. The call predictor returns one probability for a defined event and generates no text.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call predictor returns one probability for a defined event and generates no text.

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

<a id="quiz-23-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `steps` to `[0.5, 0.5]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-1.md) · [Fresh retry](practice/23-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-23-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Generating a sequence samples successive choices. The call predictor returns one probability for a defined event and generates no text.

**Check your understanding.** How does generating tokens differ from returning the seven-day subscription probability?

**Try it.** Would generating plausible call histories establish that a predictive model performs well on real customers?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-1)

**You’re ready to continue when you can distinguish plausible generated examples from independent evidence of performance** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.2 · Large Language Models (LLMs)](../02-large-language-models-llms/README.md#large-language-models-llms). There you will identify when a generated answer requires current application data.

<!-- learning-navigation: start 23.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 2 of 19 in this chapter**
> 📍 Course step 385 of 579 · Current lesson 23.1
>
> **[Next → 23.2 Large Language Models (LLMs)](../02-large-language-models-llms/README.md#large-language-models-llms)**
>
> [← Previous · 23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/01-generative-modeling-foundations/figures/23-1.png)

<!-- learning-navigation: end 23.1 bottom -->
