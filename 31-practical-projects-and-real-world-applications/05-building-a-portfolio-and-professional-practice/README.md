<!-- node-id: 31.5; role: topic -->
# Building a Portfolio and Professional Practice

**By the end of this unit, you can present a result alongside the information needed to judge it.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) → 31.5 Building a Portfolio and Professional Practice

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 31.5.1 | Section | [Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence) |

**Build on the parent lesson.** [31 · Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) introduces how to assemble evidence that lets another learner repeat one complete project.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Building a Portfolio and Professional Practice](#lesson-31-5-part-1) · [2. Work it out · Present a result alongside the information needed to judge it](#lesson-31-5-part-2) · [3. Model and app · What should a portfolio report if the constant baseline beats the trained model?](#lesson-31-5-part-3) · [Practice and answers](#lesson-31-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 6 of 7 in this chapter**
> 📍 Course step 492 of 579 · Current lesson 31.5
>
> **[Next → 31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence)**
>
> [← Previous · 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-5)

<!-- learning-navigation: end 31.5 top -->

</details>

<a id="lesson-31-5-part-1"></a>

<p class="lesson-band"><strong>Topic 31.5 / Steps 1–3 · Building a Portfolio and Professional Practice</strong></p>

<a id="lesson-31-5-step-1"></a>

## 1. Introduction: build intuition

A favorable number is hard to interpret alone. Can a reader reproduce your claim?

Report the negative result alongside the working interface.

<a id="lesson-31-5-step-2"></a>

## 2. What it is and why it matters

A portfolio entry should include the question, fixture version, evaluation boundary and run evidence. A screenshot cannot reveal which cases were used. Compare the entry's evidence fields with the selected reporting contract.

**In the shared project.** A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

<a id="lesson-31-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Choose portfolio material that lets another person reproduce both a result and its limitations.

<a id="lesson-31-5-part-2"></a>

<p class="lesson-band"><strong>Topic 31.5 / Steps 4–5 · Work it out · Present a result alongside the information needed to judge it</strong></p>

<a id="lesson-31-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![fields = ['question', 'run'] gives ['split'].](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5.png)

Follow the input into the calculation. This is a minimal contract. The reader also needs enough context to judge relevance, uncertainty and limitations.

<a id="lesson-31-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A favorable number is hard to interpret alone. Use this case to present a result alongside the information needed to judge it.

**Worked reasoning.** Name the metric, comparison baseline, evaluation population and a case where the model struggled.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 31.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>fields</code> | <code>[&#x27;question&#x27;, &#x27;run&#x27;]</code> |
| Terminal · final line | <code>[&#x27;split&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/examples/31-5.py`. [Open the script](examples/31-5.py).

```python
fields = ['question', 'run']
required={'question','split','run'}
print(sorted(required-set(fields)))
```

Expected output

```text
['split']
```

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-31-5-part-3"></a>

<p class="lesson-band"><strong>Topic 31.5 / Steps 6–7 · Model and app · What should a portfolio report if the constant baseline beats the trained model?</strong></p>

<a id="lesson-31-5-step-6"></a>

## 6. Show how to apply the concept to a model

Report the negative result alongside the working interface. A baseline can be more accurate even when the trained project runs correctly.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A baseline can be more accurate even when the trained project runs correctly.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-31-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `fields` to `['question', 'split', 'run']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-5.md) · [Fresh retry](practice/31-5.md). Move on when you can justify your output on a new case.

- [31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-31-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Report the negative result alongside the working interface. A baseline can be more accurate even when the trained project runs correctly.

**Check your understanding.** What should a portfolio report if the constant baseline beats the trained model?

**Try it.** Your portfolio shows a single favorable score. What accompanying evidence lets a reader judge the result?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-31-5)

**You’re ready to continue when you can present a result alongside the information needed to judge it** on the closing exercise and explain how you checked your answer.

**Next unit.** [31.5.1 · Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence). There you will link portfolio evidence to the exact data and program that produced it.

<!-- learning-navigation: start 31.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 6 of 7 in this chapter**
> 📍 Course step 492 of 579 · Current lesson 31.5
>
> **[Next → 31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence)**
>
> [← Previous · 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-5)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5.png)

<!-- learning-navigation: end 31.5 bottom -->
