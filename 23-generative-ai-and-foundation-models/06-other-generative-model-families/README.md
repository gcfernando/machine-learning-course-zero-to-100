<!-- node-id: 23.6; role: topic -->
# Other Generative Model Families

**By the end of this unit, you can check both diversity and coverage of important cases in generated data.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.6 Other Generative Model Families

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 23.6.1 | Section | [Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models) |

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Other Generative Model Families](#lesson-23-6-part-1) · [2. Work it out · Check both diversity and coverage of important cases in generated data](#lesson-23-6-part-2) · [3. Model and app · Why define the generated object before choosing a generative family?](#lesson-23-6-part-3) · [Practice and answers](#lesson-23-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 16 of 19 in this chapter**
> 📍 Course step 399 of 579 · Current lesson 23.6
>
> **[Next → 23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models)**
>
> [← Previous · 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-6)

<!-- learning-navigation: end 23.6 top -->

</details>

<a id="lesson-23-6-part-1"></a>

<p class="lesson-band"><strong>Topic 23.6 / Steps 1–3 · Other Generative Model Families</strong></p>

<a id="lesson-23-6-step-1"></a>

## 1. Introduction: build intuition

Ten visually different examples can all show the common case. What does a denoiser predict?

A generative model must specify what it generates.

<a id="lesson-23-6-step-2"></a>

## 2. What it is and why it matters

A scalar signal has been perturbed by additive noise. A simple denoiser subtracts its predicted noise from the observed value. Training diffusion models generalizes this operation over noise levels; sampling uses a schedule of reverse steps. VAEs use latent variables, and GANs learn through a discriminator.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Choose a generative family by the kind of output, sampling constraints and coverage the application demands.

<a id="lesson-23-6-part-2"></a>

<p class="lesson-band"><strong>Topic 23.6 / Steps 4–5 · Work it out · Check both diversity and coverage of important cases in generated data</strong></p>

<a id="lesson-23-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![noisy_and_estimate = [6, 2] gives 4.](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6.png)

Follow the input into the calculation. This one-step calculation illustrates the prediction target. It does not simulate a full diffusion model.

<a id="lesson-23-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Ten visually different examples can all show the common case. Use this case to check both diversity and coverage of important cases in generated data.

**Worked reasoning.** Tally coverage of rare categories separately from surface variation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>noisy_and_estimate</code> | <code>[6, 2]</code> |
| Line 2 · <code>noisy</code> | <code>6</code> |
| Line 2 · <code>noise</code> | <code>2</code> |
| Terminal · final line | <code>4</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/06-other-generative-model-families/examples/23-6.py`. [Open the script](examples/23-6.py).

```python
noisy_and_estimate = [6, 2]
noisy,noise=noisy_and_estimate
print(noisy-noise)
```

Expected output

```text
4
```

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-23-6-part-3"></a>

<p class="lesson-band"><strong>Topic 23.6 / Steps 6–7 · Model and app · Why define the generated object before choosing a generative family?</strong></p>

<a id="lesson-23-6-step-6"></a>

## 6. Show how to apply the concept to a model

A generative model must specify what it generates. A vector of channel indicators is an input representation, not a synthetic customer conversation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

A vector of channel indicators is an input representation, not a synthetic customer conversation.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-23-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `noisy_and_estimate` to `[6, -1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-6.md) · [Fresh retry](practice/23-6.md). Move on when you can justify your output on a new case.

- [23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md)

[Chapter](../README.md) · [Home](../../README.md)

> [!TIP]
> [Compute an invertible flow density, compare score/velocity targets and check a GAN gradient](../../docs/advanced-depth-workshop.md#normalizing-flow).

<a id="lesson-23-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A generative model must specify what it generates. A vector of channel indicators is an input representation, not a synthetic customer conversation.

**Check your understanding.** Why define the generated object before choosing a generative family?

**Try it.** A generator creates visually diverse examples that omit rare cases. Which two properties should you evaluate separately?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-6)

**You’re ready to continue when you can check both diversity and coverage of important cases in generated data** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.6.1 · Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models). There you will interpret relative energy scores without treating them as normalized probabilities.

<!-- learning-navigation: start 23.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 16 of 19 in this chapter**
> 📍 Course step 399 of 579 · Current lesson 23.6
>
> **[Next → 23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models)**
>
> [← Previous · 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-6)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6.png)

<!-- learning-navigation: end 23.6 bottom -->
