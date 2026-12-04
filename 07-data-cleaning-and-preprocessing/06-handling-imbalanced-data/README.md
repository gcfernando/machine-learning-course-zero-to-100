<!-- node-id: 7.6; role: topic -->
# Count the rare class before resampling

**By the end of this unit, you can change the class balance of training data without altering the final evaluation group.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → 7.6 Handling Imbalanced Data

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.6.1 | Section | [Check the probability behind a high alert count](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count) |

**Build on the parent lesson.** [7 · Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) introduces how to choose how to handle a replay, a missing count and an invalid count.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Count the rare class before resampling](#lesson-7-6-part-1) · [2. Work it out · Change the class balance of training data without altering the final evaluation group](#lesson-7-6-part-2) · [3. Model and app · Would oversampling positives change the natural seven-day prevalence seen during fitting?](#lesson-7-6-part-3) · [Practice and answers](#lesson-7-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 32 of 33 in this chapter**
> 📍 Course step 134 of 579 · Current lesson 7.6
>
> **[Next → 7.6.1 Check the probability behind a high alert count](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)**
>
> [← Previous · 7.5.6 Validate coordinates and links](../05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-6)

<!-- learning-navigation: end 7.6 top -->

</details>

<a id="lesson-7-6-part-1"></a>

<p class="lesson-band"><strong>Topic 7.6 / Steps 1–3 · Count the rare class before resampling</strong></p>

<a id="lesson-7-6-step-1"></a>

## 1. Introduction: build intuition

Would oversampling positives change the natural seven-day prevalence seen during fitting?

Count positives in the training cohort before altering class proportions.

<a id="lesson-7-6-step-2"></a>

## 2. What it is and why it matters

Two positive cases among twenty observations give a positive fraction of one tenth. Copy the two positive rows until there are eighteen positive rows and eighteen negative rows. The new half-positive training table changes the learning problem. Keep real validation and test proportions. Use recall for recovered positives and precision for positives among alerts. Costs and alert capacity determine which trade-off is useful.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Measure class counts in the fitting population before considering weighting or resampling. Preserve evaluation prevalence.

<a id="lesson-7-6-part-2"></a>

<p class="lesson-band"><strong>Topic 7.6 / Steps 4–5 · Work it out · Change the class balance of training data without altering the final evaluation group</strong></p>

<a id="lesson-7-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

<a id="lesson-7-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose rare positive training calls are sampled twice. Use this case to change the class balance of training data without altering the final evaluation group.

**Worked reasoning.** Their apparent training share rises even though the population has not changed. Keep final calls in their original proportions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.6.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>0.1 0.5</code> |

</details>

**Run the miniature calculation.**

![Original: 2 in 20; Resampled: 18 in 36](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/examples/7-6.py`. [Open the script](examples/7-6.py).

```python
train = [1]*2+[0]*18
resampled = train+[1]*16
print(sum(train)/len(train),sum(resampled)/len(resampled))
```

Expected output

```text
0.1 0.5
```



**Under-sampling.** If training contains 90 negatives and 10 positives, keeping only 10 negatives creates a balanced training set of 20. This discards 80 negatives. Leave the evaluation distribution representative of deployment.

**Over-sampling.** Duplicating positive training examples can give them greater influence on the loss. Duplicating them before splitting can put copies on both sides of evaluation. Resample within the training partition only.

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-7-6-part-3"></a>

<p class="lesson-band"><strong>Topic 7.6 / Steps 6–7 · Model and app · Would oversampling positives change the natural seven-day prevalence seen during fitting?</strong></p>

<a id="lesson-7-6-step-6"></a>

## 6. Show how to apply the concept to a model

It changes the sample mix. Evaluate and calibrate using cohorts that represent the intended population.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Count positives in the training cohort before altering class proportions.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-7-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> One positive and nine negatives form a training fold. How many extra positive copies yield a 50/50 fitting set? Where should copying occur?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-6.md) · [Fresh retry](practice/7-6.md)

Continue when you can give both the result and the reason for the action.

- [7.6.1 Check Probabilities After Resampling](01-check-probabilities-after-resampling.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count positives in the training cohort before altering class proportions.

**Check your understanding.** Would oversampling positives change the natural seven-day prevalence seen during fitting?

**Try it.** The fitting cohort contains 28 positives among 96 calls. Which rows may be resampled during model selection?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-6)

**You’re ready to continue when you can change the class balance of training data without altering the final evaluation group** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.6.1 · Check Probabilities After Resampling](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count). There you will distinguish the positive rate among alerts from the probability assigned to each alert.

<!-- learning-navigation: start 7.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 32 of 33 in this chapter**
> 📍 Course step 134 of 579 · Current lesson 7.6
>
> **[Next → 7.6.1 Check the probability behind a high alert count](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)**
>
> [← Previous · 7.5.6 Validate coordinates and links](../05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-6)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6.png)

<!-- learning-navigation: end 7.6 bottom -->
