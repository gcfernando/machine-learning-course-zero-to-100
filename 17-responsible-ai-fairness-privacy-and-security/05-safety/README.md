<!-- node-id: 17.5; role: topic -->
# Plan abstention, robustness and resource evidence

**By the end of this unit, you can report coverage when a system can defer difficult cases.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → 17.5 Safety and Robustness

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17 · Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) introduces how to identify who can review, correct and communicate a disputed contact decision.

**Before you start.** A policy specifies an action. Accountability means that someone is assigned to examine that action and can respond when it is disputed. [Revisit 5.1 · Problem Definition](../../05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model).

<!-- unit-reading-map -->

**In this unit**

[1. Plan abstention, robustness and resource evidence](#lesson-17-5-part-1) · [2. Work it out · Report coverage when a system can defer difficult cases](#lesson-17-5-part-2) · [3. Model and app · What would be required to turn an unknown-channel warning into abstention?](#lesson-17-5-part-3) · [Practice and answers](#lesson-17-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 11 of 11 in this chapter**
> 📍 Course step 316 of 579 · Current lesson 17.5
>
> **[Next → 18 Deep learning](../../18-deep-learning/README.md#deep-learning)**
>
> [← Previous · 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-5)

<!-- learning-navigation: end 17.5 top -->

</details>

<a id="lesson-17-5-part-1"></a>

<p class="lesson-band"><strong>Topic 17.5 / Steps 1–3 · Plan abstention, robustness and resource evidence</strong></p>

<a id="lesson-17-5-step-1"></a>

## 1. Introduction: build intuition

If only three of five calls receive automated decisions, report three-fifths coverage alongside their errors. When should a system defer?

An unseen channel is flagged while the demo still returns a probability.

<a id="lesson-17-5-step-2"></a>

## 2. What it is and why it matters

A model can route scores near .5 to human review. Report automated coverage,errors among automated decisions,remaining review queue and final resolved outcomes. Capacity matters: sending every difficult case to an unavailable reviewer does not resolve it. Distribution shift and input noise call for investigation; a drift alarm alone cannot establish performance loss.

Use safety evaluations and red-team scenarios matched to concrete intended uses and harms. Record failures,repair and regression checks. Estimate energy using measured power and elapsed hours; carbon depends on a stated emissions factor and location/time uncertainty. Include training,inference and measurement boundaries. A small desktop estimate is an educational calculation whose factor is fictional.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use operational records to review actual decisions. A numerical score alone cannot resolve a complaint or establish fairness.

Use abstention for cases lacking reliable support when a viable review path exists. Include resource and coverage costs.

<a id="lesson-17-5-part-2"></a>

<p class="lesson-band"><strong>Topic 17.5 / Steps 4–5 · Work it out · Report coverage when a system can defer difficult cases</strong></p>

<a id="lesson-17-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Scores.1,.45,.55,.9. Automate outside[.3,.7]. Coverage2/4. Energy.2kWh; emissions.08kg.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/05-safety/figures/17.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If only three of five calls receive automated decisions, report three-fifths coverage alongside their errors. Use this case to report coverage when a system can defer difficult cases.

**Worked reasoning.** The other two cases still require a defined response.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>scores</code> | <code>[0.1, 0.45, 0.55, 0.9]</code> |
| Line 2 · <code>automated</code> | <code>[0.1, 0.9]</code> |
| Line 5 · <code>energy_kwh</code> | <code>0.2</code> |
| Terminal · final line | <code>0.2 0.08000000000000002</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.5.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/05-safety/examples/17.5.py`.

```python
scores = [.1,.45,.55,.9]
automated = [s for s in scores if s<.3 or s>.7]
print("automated",len(automated),"of",len(scores))
power_watts, hours, factor = 100.,2.,.4
energy_kwh = power_watts/1000*hours
print(energy_kwh,energy_kwh*factor)
```

Expected output

```text
automated 2 of 4
0.2 0.08000000000000002
```

**Read the result.** Only the two outer scores meet the automation rule. Separately, 100 watts for two hours equals 0.2 kilowatt-hours. Keep the automated fraction and energy estimate in their respective units.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-17-5-part-3"></a>

<p class="lesson-band"><strong>Topic 17.5 / Steps 6–7 · Model and app · What would be required to turn an unknown-channel warning into abstention?</strong></p>

<a id="lesson-17-5-step-6"></a>

## 6. Show how to apply the concept to a model

An unseen channel is flagged while the demo still returns a probability. A real abstention policy also needs a review path and capacity.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A real abstention policy also needs a review path and capacity.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-17-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use power50W for three hours with the same illustrative factor. Report energy and estimated emissions. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.5.md) · [Fresh retry](practice/17.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-17-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An unseen channel is flagged while the demo still returns a probability. A real abstention policy also needs a review path and capacity.

**Check your understanding.** What would be required to turn an unknown-channel warning into abstention?

**Try it.** A constructed abstention policy automates only two of four decisions. What should you report alongside the error on automated cases?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-5)

**You’re ready to continue when you can report coverage when a system can defer difficult cases** on the closing exercise and explain how you checked your answer.

**Next unit.** [18 · Deep Learning](../../18-deep-learning/README.md#deep-learning). There you will explain what a neural network can and cannot learn from the available call inputs.

<!-- learning-navigation: start 17.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 11 of 11 in this chapter**
> 📍 Course step 316 of 579 · Current lesson 17.5
>
> **[Next → 18 Deep learning](../../18-deep-learning/README.md#deep-learning)**
>
> [← Previous · 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-5)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/05-safety/figures/17.5.png)

<!-- learning-navigation: end 17.5 bottom -->
