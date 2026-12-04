<!-- node-id: 13.2.2; role: section -->
# Compare representation similarities

**By the end of this unit, you can decide which two versions of an example should be treated as related.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.2 Self-Supervised Learning](README.md#create-supervision-from-the-input-itself) → 13.2.2 Contrastive and Non-Contrastive Learning

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.2 · Self-Supervised Learning](README.md#create-supervision-from-the-input-itself) introduces how to construct a training question from the observed inputs themselves.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Compare representation similarities](#lesson-13-2-2-part-1) · [2. Work it out · Decide which two versions of an example should be treated as related](#lesson-13-2-2-part-2) · [3. Model and app · What does equality of channel vectors establish?](#lesson-13-2-2-part-3) · [Practice and answers](#lesson-13-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 9 of 14 in this chapter**
> 📍 Course step 250 of 579 · Current lesson 13.2.2
>
> **[Next → 13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)**
>
> [← Previous · 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2-2)

<!-- learning-navigation: end 13.2.2 top -->

</details>

<a id="lesson-13-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 13.2.2 / Steps 1–3 · Compare representation similarities</strong></p>

<a id="lesson-13-2-2-step-1"></a>

## 1. Introduction: build intuition

Before declaring two views equivalent, name the information the representation should preserve. Which examples should be close?

Compare channel vectors with a declared similarity.

<a id="lesson-13-2-2-step-2"></a>

## 2. What it is and why it matters

Contrastive learning treats two valid views of one example as a positive pair and other examples as negatives. InfoNCE assigns more probability to the positive similarity among candidate similarities, controlled by temperature. SimCLR forms paired augmentations; MoCo maintains a momentum encoder and a queue.

BYOL and SimSiam use predictor/target asymmetry rather than explicit negatives. DINO distills teacher predictions into a student with centering and sharpening. Their collapse-prevention mechanisms matter; setting all embeddings equal can appear consistent while representing nothing useful. CLIP pairs images with text and learns a shared similarity space. This calculation isolates one contrastive loss term and does not claim pretrained capabilities.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Compare representations when similarity is explicitly defined for positive and negative pairs.

<a id="lesson-13-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 13.2.2 / Steps 4–5 · Work it out · Decide which two versions of an example should be treated as related</strong></p>

<a id="lesson-13-2-2-step-4"></a>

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

![Positive similarity1. Negative similarity0. Softmax probability.731059. InfoNCE loss.313262 nats.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Before declaring two views equivalent, name the information the representation should preserve. Use this case to decide which two versions of an example should be treated as related.

**Worked reasoning.** Two edits of the same call may change that information.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>positive_similarity</code> | <code>1</code> |
| Line 3 · <code>negative_similarity</code> | <code>0</code> |
| Line 5 · <code>p</code> | <code>0.731059</code> |
| Terminal · final line | <code>0.731059 0.313262</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.2.py`.

```python
import math
positive_similarity = 1.
negative_similarity = 0.
temperature = 1.
p = math.exp(positive_similarity/temperature)/(math.exp(positive_similarity/temperature)+math.exp(negative_similarity/temperature))
print(round(p,6), round(-math.log(p),6))
```

Expected output

```text
0.731059 0.313262
```

**Read the result.** At temperature 1 the positive pair receives about 0.731 of the two-pair probability. Taking its negative logarithm gives a loss of about 0.313. The second value is a penalty for the first.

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

<a id="lesson-13-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 13.2.2 / Steps 6–7 · Model and app · What does equality of channel vectors establish?</strong></p>

<a id="lesson-13-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Compare channel vectors with a declared similarity. Equal vectors identify the same representation even when outcomes disagree.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Equal vectors identify the same representation even when outcomes disagree.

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

<a id="quiz-13-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use positive and negative similarities both zero. Compute positive probability and loss. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.2.md) · [Fresh retry](practice/13.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare channel vectors with a declared similarity. Equal vectors identify the same representation even when outcomes disagree.

**Check your understanding.** What does equality of channel vectors establish?

**Try it.** What must you decide before treating two altered call records as a positive pair for contrastive training?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-2-2)

**You’re ready to continue when you can decide which two versions of an example should be treated as related** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.2.3 · Using Self-Supervised Representations](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe). There you will test a learned representation while holding its encoder fixed.

<!-- learning-navigation: start 13.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 9 of 14 in this chapter**
> 📍 Course step 250 of 579 · Current lesson 13.2.2
>
> **[Next → 13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)**
>
> [← Previous · 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.2.png)

<!-- learning-navigation: end 13.2.2 bottom -->
