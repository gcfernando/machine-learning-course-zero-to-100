<!-- node-id: 40.3.1; role: section -->
# Apply the saved contract without fitting again

**By the end of this unit, you can fill a later blank using the frozen replacement while checking the filled flag in the cleaned row.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.3 Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) → 40.3.1 Apply the Saved Contract Without Fitting Again

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.3 · Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) introduces how to apply the saved cleaning rules when a later valid value exceeds the training maximum.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Apply the saved contract without fitting again](#lesson-40-3-1-part-1) · [2. Work it out · Fill a later blank using the frozen replacement while checking the filled flag in the cleaned row](#lesson-40-3-1-part-2) · [3. Model and app · How does the encoder handle a category missing from its training set?](#lesson-40-3-1-part-3) · [Practice and answers](#lesson-40-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 8 of 12 in this chapter**
> 📍 Course step 575 of 579 · Current lesson 40.3.1
>
> **[Next → 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)**
>
> [← Previous · 40.3 Use the same rules on later orders](README.md#use-the-same-rules-on-later-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.1)

<!-- learning-navigation: end 40.3.1 top -->

</details>

<a id="lesson-40-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 40.3.1 / Steps 1–3 · Apply the saved contract without fitting again</strong></p>

<a id="lesson-40-3-1-step-1"></a>

## 1. Introduction: build intuition

A later file has a blank and a large valid count. How does the encoder handle a category missing from its training set?

Apply the saved email and phone mapping to an unseen channel.

<a id="lesson-40-3-1-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

A contract is a stored agreement about how input becomes output. Save replacement 4 with aliases and the flag limit. Applying it reads those settings. Learning it again on later records would change the experiment. Keep service missing distinct from unfamiliar.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Check that applying a saved cleaning rule cannot update its fitted values.

<a id="lesson-40-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 40.3.1 / Steps 4–5 · Work it out · Fill a later blank using the frozen replacement while checking the filled flag in the cleaned row</strong></p>

<a id="lesson-40-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Apply the saved contract without fitting again. Stored replacement equals 4; Later B001 count equals 100.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A later file has a blank and a large valid count. Use this case to fill a later blank using the frozen replacement while checking the filled flag in the cleaned row.

**Worked reasoning.** Use the saved training replacement for the blank. The large value supplies no new fitting information.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>contract</code> | <code>{&#x27;replacement&#x27;: 4, &#x27;review_above&#x27;: 20}</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
contract = {'replacement': 4, 'review_above': 20}
print(contract['replacement'])
print(100 > contract['review_above'])
```

```powershell
python examples/cleaning/40.3.1.py
```

Expected output

```text
4
True
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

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

<a id="lesson-40-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 40.3.1 / Steps 6–7 · Model and app · How does the encoder handle a category missing from its training set?</strong></p>

<a id="lesson-40-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Apply the saved email and phone mapping to an unseen channel. Keep the all-zero representation and report the unfamiliar value.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep the all-zero representation and report the unfamiliar value.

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

<a id="quiz-40.3.1"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Stored replacement is 5. A new service Moon arrives with blank count. State output count, service category and audit content.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.1.md) · [Fresh retry](practice/40.3.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

<a id="lesson-40-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Apply the saved email and phone mapping to an unseen channel. Keep the all-zero representation and report the unfamiliar value.

**Check your understanding.** How does the encoder handle a category missing from its training set?

**Try it.** The saved stock replacement is 5. A later batch contains a blank and 99. What is the filled value and why?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-3-1)

**You’re ready to continue when you can fill a later blank using the frozen replacement while checking the filled flag in the cleaned row** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.3.2 · Run and Check One Complete Cleaning Job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job). There you will verify repeatability by comparing cleaned records and their audit trail.

<!-- learning-navigation: start 40.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 8 of 12 in this chapter**
> 📍 Course step 575 of 579 · Current lesson 40.3.1
>
> **[Next → 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)**
>
> [← Previous · 40.3 Use the same rules on later orders](README.md#use-the-same-rules-on-later-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.1.png)

<!-- learning-navigation: end 40.3.1 bottom -->
