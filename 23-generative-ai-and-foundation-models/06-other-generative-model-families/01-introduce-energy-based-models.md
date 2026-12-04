<!-- node-id: 23.6.1; role: section -->
# Introduce Energy-Based Models

**By the end of this unit, you can interpret relative energy scores without treating them as normalized probabilities.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.6 Other Generative Model Families](README.md#other-generative-model-families) → 23.6.1 Introduce Energy-Based Models

**Build on the parent lesson.** [23.6 · Other Generative Model Families](README.md#other-generative-model-families) introduces how to check both diversity and coverage of important cases in generated data.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Introduce Energy-Based Models](#lesson-23-6-1-part-1) · [2. Work it out · Interpret relative energy scores without treating them as normalized probabilities](#lesson-23-6-1-part-2) · [3. Model and app · Can a raw energy value be displayed as a probability?](#lesson-23-6-1-part-3) · [Practice and answers](#lesson-23-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 17 of 19 in this chapter**
> 📍 Course step 400 of 579 · Current lesson 23.6.1
>
> **[Next → 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)**
>
> [← Previous · 23.6 Other Generative Model Families](README.md#other-generative-model-families)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-6-1)

<!-- learning-navigation: end 23.6.1 top -->

</details>

<a id="lesson-23-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 23.6.1 / Steps 1–3 · Introduce Energy-Based Models</strong></p>

<a id="lesson-23-6-1-step-1"></a>

## 1. Introduction: build intuition

A lower energy ranks one candidate as more favored under the model. Which state does an energy model favor?

An energy score orders possibilities; turning scores into probabilities requires normalization over a declared outcome space.

<a id="lesson-23-6-1-step-2"></a>

## 2. What it is and why it matters

In a two-state energy model, probabilities are proportional to exp(−energy). State A has energy zero. A larger energy for B lowers its probability. Divide its weight by the sum of both weights to normalize.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use energy comparisons for relative preference unless a justified normalization supplies probabilities.

<a id="lesson-23-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 23.6.1 / Steps 4–5 · Work it out · Interpret relative energy scores without treating them as normalized probabilities</strong></p>

<a id="lesson-23-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![energy_b = 0 gives 0.5.](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6-1.png)

Follow the input into the calculation. A relative energy difference matters; adding the same constant to both energies leaves probabilities unchanged.

<a id="lesson-23-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A lower energy ranks one candidate as more favored under the model. Use this case to interpret relative energy scores without treating them as normalized probabilities.

**Worked reasoning.** Converting that ranking into probabilities requires normalization over the possible candidates.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>energy_b</code> | <code>0</code> |
| Line 3 · <code>w</code> | <code>1</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/06-other-generative-model-families/examples/23-6-1.py`. [Open the script](examples/23-6-1.py).

```python
energy_b = 0
from math import exp
w=exp(-energy_b)
print(round(w/(1+w),3))
```

Expected output

```text
0.5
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

<a id="lesson-23-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 23.6.1 / Steps 6–7 · Model and app · Can a raw energy value be displayed as a probability?</strong></p>

<a id="lesson-23-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

An energy score orders possibilities; turning scores into probabilities requires normalization over a declared outcome space.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

An energy score orders possibilities; turning scores into probabilities requires normalization over a declared outcome space.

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

<a id="quiz-23-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `energy_b` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-6-1.md) · [Fresh retry](practice/23-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An energy score orders possibilities; turning scores into probabilities requires normalization over a declared outcome space.

**Check your understanding.** Can a raw energy value be displayed as a probability?

**Try it.** A model assigns a lower energy to candidate A than B. Does that alone give A’s normalized probability?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-6-1)

**You’re ready to continue when you can interpret relative energy scores without treating them as normalized probabilities** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.7 · LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops). There you will record the versions needed to reproduce a generated explanation.

<!-- learning-navigation: start 23.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 17 of 19 in this chapter**
> 📍 Course step 400 of 579 · Current lesson 23.6.1
>
> **[Next → 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)**
>
> [← Previous · 23.6 Other Generative Model Families](README.md#other-generative-model-families)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-6-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6-1.png)

<!-- learning-navigation: end 23.6.1 bottom -->
