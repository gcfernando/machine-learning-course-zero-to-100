<!-- node-id: 13.2; role: topic -->
# Create supervision from the input itself

**By the end of this unit, you can construct a training question from the observed inputs themselves.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → 13.2 Self-Supervised Learning

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 13.2.1 | Section | [Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target) |
| 13.2.2 | Section | [Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities) |
| 13.2.3 | Section | [Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13 · Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) introduces how to design a label-scarce experiment while preserving genuine outcomes for evaluation.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Create supervision from the input itself](#lesson-13-2-part-1) · [2. Work it out · Construct a training question from the observed inputs themselves](#lesson-13-2-part-2) · [3. Model and app · How can an input field supply a practice label?](#lesson-13-2-part-3) · [Practice and answers](#lesson-13-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 7 of 14 in this chapter**
> 📍 Course step 248 of 579 · Current lesson 13.2
>
> **[Next → 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)**
>
> [← Previous · 13.1.4 Audit continuous pseudo-labels in regression](../01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2)

<!-- learning-navigation: end 13.2 top -->

</details>

<a id="lesson-13-2-part-1"></a>

<p class="lesson-band"><strong>Topic 13.2 / Steps 1–3 · Create supervision from the input itself</strong></p>

<a id="lesson-13-2-step-1"></a>

## 1. Introduction: build intuition

Hide the channel on a copy of a known row and ask a model to recover it. Where does the target come from without human labels?

Hide a field and try reconstructing it from inputs.

<a id="lesson-13-2-step-2"></a>

## 2. What it is and why it matters

A sequence such as pack,ship,deliver yields pack as input and ship as next-token target, then ship and deliver. The data supplies the supervisory relation. A useful pretext task can teach representations that transfer to a labeled task. It need not match that downstream goal perfectly.

Use only permitted pretraining data. Near-duplicate documents or future records in pretraining can contaminate a downstream test. Split at the original unit before generating windows or augmentations, so related views do not cross evaluation boundaries. Track source and time even though no human target was purchased.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Create supervision from the input when a proxy task can teach a relevant representation.

<a id="lesson-13-2-part-2"></a>

<p class="lesson-band"><strong>Topic 13.2 / Steps 4–5 · Work it out · Construct a training question from the observed inputs themselves</strong></p>

<a id="lesson-13-2-step-4"></a>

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

![Raw sequence pack,ship,deliver. Shift target one position. Pairs(pack,ship),(ship,deliver). Input generates supervision.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Hide the channel on a copy of a known row and ask a model to recover it. Use this case to construct a training question from the observed inputs themselves.

**Worked reasoning.** The original channel supplies the answer without using the later subscription outcome.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>tokens</code> | <code>[&#x27;pack&#x27;, &#x27;ship&#x27;, &#x27;deliver&#x27;]</code> |
| Line 2 · <code>pairs</code> | <code>[[&#x27;pack&#x27;, &#x27;ship&#x27;], [&#x27;ship&#x27;, &#x27;deliver&#x27;]]</code> |
| Terminal · final line | <code>[(&#x27;pack&#x27;, &#x27;ship&#x27;), (&#x27;ship&#x27;, &#x27;deliver&#x27;)]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.py`.

```python
tokens = ["pack","ship","deliver"]
pairs = list(zip(tokens[:-1], tokens[1:]))
print(pairs)
```

Expected output

```text
[('pack', 'ship'), ('ship', 'deliver')]
```

**Read the result.** The target for pack is the next observed token, ship. Sliding the window forward yields ship followed by deliver. The sequence supplies supervision without someone annotating either pair.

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

<a id="lesson-13-2-part-3"></a>

<p class="lesson-band"><strong>Topic 13.2 / Steps 6–7 · Model and app · How can an input field supply a practice label?</strong></p>

<a id="lesson-13-2-step-6"></a>

## 6. Show how to apply the concept to a model

Hide a field and try reconstructing it from inputs. This creates a training target without asking for the later subscription.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

This creates a training target without asking for the later subscription.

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

<a id="quiz-13-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Append receive to the sequence. Show the additional training pair and identify its target. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.md) · [Fresh retry](practice/13.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md)
- [13.2.2 Compare representation similarities](02-compare-representation-similarities.md)
- [13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md)

<a id="lesson-13-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Hide a field and try reconstructing it from inputs. This creates a training target without asking for the later subscription.

**Check your understanding.** How can an input field supply a practice label?

**Try it.** Can you construct a learning signal from an observed contact count without using subscribed_within_7d?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-2)

**You’re ready to continue when you can construct a training question from the observed inputs themselves** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.2.1 · Pretext Tasks](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target). There you will choose an observed value that can be hidden and checked in a reconstruction task.

<!-- learning-navigation: start 13.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 7 of 14 in this chapter**
> 📍 Course step 248 of 579 · Current lesson 13.2
>
> **[Next → 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)**
>
> [← Previous · 13.1.4 Audit continuous pseudo-labels in regression](../01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.png)

<!-- learning-navigation: end 13.2 bottom -->
