<!-- node-id: 13.2.1; role: section -->
# Choose a pretext task with a valid target

**By the end of this unit, you can choose an observed value that can be hidden and checked in a reconstruction task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.2 Self-Supervised Learning](README.md#create-supervision-from-the-input-itself) → 13.2.1 Pretext Tasks

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.2 · Self-Supervised Learning](README.md#create-supervision-from-the-input-itself) introduces how to construct a training question from the observed inputs themselves.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a pretext task with a valid target](#lesson-13-2-1-part-1) · [2. Work it out · Choose an observed value that can be hidden and checked in a reconstruction task](#lesson-13-2-1-part-2) · [3. Model and app · Which blanks have known answers in a reconstruction exercise?](#lesson-13-2-1-part-3) · [Practice and answers](#lesson-13-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 8 of 14 in this chapter**
> 📍 Course step 249 of 579 · Current lesson 13.2.1
>
> **[Next → 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)**
>
> [← Previous · 13.2 Create supervision from the input itself](README.md#create-supervision-from-the-input-itself)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2-1)

<!-- learning-navigation: end 13.2.1 top -->

</details>

<a id="lesson-13-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 13.2.1 / Steps 1–3 · Choose a pretext task with a valid target</strong></p>

<a id="lesson-13-2-1-step-1"></a>

## 1. Introduction: build intuition

Cover a recorded two, make a guess, and uncover it. What should the model reconstruct?

Hiding an observed count gives a known answer for a reconstruction check.

<a id="lesson-13-2-1-step-2"></a>

## 2. What it is and why it matters

Next-token prediction hides future tokens using a causal mask. Masked language modeling hides selected tokens while allowing surrounding context. Masked-image modeling reconstructs hidden image patches. Rotation prediction asks which applied rotation produced an image; a jigsaw task asks about patch arrangement.

The two-dimensional patch example masks one cell and retains its original value as the reconstruction target. Masking must happen after the original image's split assignment. The mask location cannot expose the target through a copied channel. Useful augmentations and pretext tasks depend on the downstream invariances and may reward shortcuts.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Choose a pretext target that is observed before masking and can be evaluated after reconstruction.

<a id="lesson-13-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 13.2.1 / Steps 4–5 · Work it out · Choose an observed value that can be hidden and checked in a reconstruction task</strong></p>

<a id="lesson-13-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![Image[[1,2],[3,4]]. Hide cell[0,1]. Input[[1,None],[3,4]]. Reconstruction target2.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Cover a recorded two, make a guess, and uncover it. Use this case to choose an observed value that can be hidden and checked in a reconstruction task.

**Worked reasoning.** You can score that guess. Covering a genuinely unknown value gives no reference for this check.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>image</code> | <code>[[1, 2], [3, 4]]</code> |
| Line 2 · <code>row</code> | <code>0</code> |
| Line 4 · <code>masked</code> | <code>[[1, 2], [3, 4]]</code> |
| Terminal · final line | <code>[[1, None], [3, 4]] 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.1.py`.

```python
image = [[1,2],[3,4]]
row, column = 0, 1
target = image[row][column]
masked = [values.copy() for values in image]
masked[row][column] = None
print(masked, target)
```

Expected output

```text
[[1, None], [3, 4]] 2
```

**Read the result.** Cover the upper-right pixel and retain its observed value, 2, as the reconstruction target. Masking a known pixel gives you an answer against which to measure reconstruction.

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-13-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 13.2.1 / Steps 6–7 · Model and app · Which blanks have known answers in a reconstruction exercise?</strong></p>

<a id="lesson-13-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Hiding an observed count gives a known answer for a reconstruction check. An originally blank count supplies no such answer.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

An originally blank count supplies no such answer.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-13-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Mask cell[1,0]. Show masked input and target. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.1.md) · [Fresh retry](practice/13.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Hiding an observed count gives a known answer for a reconstruction check. An originally blank count supplies no such answer.

**Check your understanding.** Which blanks have known answers in a reconstruction exercise?

**Try it.** Which is a valid reconstruction check: hide a known count of 3 or hide an originally blank count?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-2-1)

**You’re ready to continue when you can choose an observed value that can be hidden and checked in a reconstruction task** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.2.2 · Contrastive and Non-Contrastive Learning](02-compare-representation-similarities.md#compare-representation-similarities). There you will decide which two versions of an example should be treated as related.

<!-- learning-navigation: start 13.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 8 of 14 in this chapter**
> 📍 Course step 249 of 579 · Current lesson 13.2.1
>
> **[Next → 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)**
>
> [← Previous · 13.2 Create supervision from the input itself](README.md#create-supervision-from-the-input-itself)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.1.png)

<!-- learning-navigation: end 13.2.1 bottom -->
