<!-- node-id: 7.6.1; role: section -->
# Check the probability behind a high alert count

**By the end of this unit, you can distinguish the positive rate among alerts from the probability assigned to each alert.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.6 Handling Imbalanced Data](README.md#count-the-rare-class-before-resampling) → 7.6.1 Check Probabilities After Resampling

**Build on the parent lesson.** [7.6 · Handling Imbalanced Data](README.md#count-the-rare-class-before-resampling) introduces how to change the class balance of training data without altering the final evaluation group.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Check the probability behind a high alert count](#lesson-7-6-1-part-1) · [2. Work it out · Distinguish the positive rate among alerts from the probability assigned to each alert](#lesson-7-6-1-part-2) · [3. Model and app · Of 96 positive action recommendations in the final cohort, how many were followed by a positive target?](#lesson-7-6-1-part-3) · [Practice and answers](#lesson-7-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 33 of 33 in this chapter**
> 📍 Course step 135 of 579 · Current lesson 7.6.1
>
> **[Next → 8 Feature engineering and feature selection](../../08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection)**
>
> [← Previous · 7.6 Count the rare class before resampling](README.md#count-the-rare-class-before-resampling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-6-1)

<!-- learning-navigation: end 7.6.1 top -->

</details>

<a id="lesson-7-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 7.6.1 / Steps 1–3 · Check the probability behind a high alert count</strong></p>

<a id="lesson-7-6-1-step-1"></a>

## 1. Introduction: build intuition

Of 96 positive action recommendations in the final cohort, how many were followed by a positive target?

Read an alert in the context of prevalence, false alarms and the chosen threshold.

<a id="lesson-7-6-1-step-2"></a>

## 2. What it is and why it matters

An intercept-only classifier trained on two positives in twenty predicts 0.1 for everyone. After oversampling it predicts 0.5 on the same features. A separate realistic calibration cohort contains two positives in twenty. For a constant score its calibrated event rate is again 0.1. Calibration checks probability reliability. Selecting a threshold for action needs a separate policy cohort. See the accompanying prevalence lab for the untouched final check.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Inspect precision and recall together when alerts are common and the event is rare.

<a id="lesson-7-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 7.6.1 / Steps 4–5 · Work it out · Distinguish the positive rate among alerts from the probability assigned to each alert</strong></p>

<a id="lesson-7-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

<a id="lesson-7-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose four calls are flagged and one subscribes. Use this case to distinguish the positive rate among alerts from the probability assigned to each alert.

**Worked reasoning.** The observed alert success fraction is one quarter. That one fraction cannot verify every individual probability.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.6.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>0.1</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

![Fit 0.1; Oversample 0.5; Calibrate on real mix](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/examples/7-6-1.py`. [Open the script](examples/7-6-1.py).

```python
from sklearn.dummy import DummyClassifier
for y in [[1]*2+[0]*18,[1]*18+[0]*18]:
    model = DummyClassifier(strategy='prior').fit([[0]]*len(y),y)
    print(model.predict_proba([[0]])[0,1])
```

Expected output

```text
0.1
0.5
```

Run the [four-cohort lab](prevalence.py) and compare the reliability and alert denominators on the final records.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-7-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 7.6.1 / Steps 6–7 · Model and app · Of 96 positive action recommendations in the final cohort, how many were followed by a positive target?</strong></p>

<a id="lesson-7-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Twenty-nine. The large alert volume alone says little about the chance that an alerted case is positive.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Read an alert in the context of prevalence, false alarms and the chosen threshold.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-7-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Your final set has 10 positives among 100. At threshold 0.3 the uncalibrated 0.5 constant alerts on all 100. Find precision and recall.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-6-1.md) · [Fresh retry](practice/7-6-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read an alert in the context of prevalence, false alarms and the chosen threshold.

**Check your understanding.** Of 96 positive action recommendations in the final cohort, how many were followed by a positive target?

**Try it.** Of 96 final calls recommended for contact, 29 subscribed. What fraction of alerts were followed by a subscription?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-6-1)

**You’re ready to continue when you can distinguish the positive rate among alerts from the probability assigned to each alert** on the closing exercise and explain how you checked your answer.

**Next unit.** [8 · Feature Engineering and Feature Selection](../../08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection). There you will turn the available call fields into an ordered row a model can use.

<!-- learning-navigation: start 7.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 33 of 33 in this chapter**
> 📍 Course step 135 of 579 · Current lesson 7.6.1
>
> **[Next → 8 Feature engineering and feature selection](../../08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection)**
>
> [← Previous · 7.6 Count the rare class before resampling](README.md#count-the-rare-class-before-resampling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-6-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6-1.png)

<!-- learning-navigation: end 7.6.1 bottom -->
