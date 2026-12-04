<!-- node-id: 7.5.1; role: section -->
# Preserve meaning when cleaning text

**By the end of this unit, you can decide whether a text normalization preserves the meaning of a field.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.1 Text Data Cleaning

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Preserve meaning when cleaning text](#lesson-7-5-1-part-1) · [2. Work it out · Decide whether a text normalization preserves the meaning of a field](#lesson-7-5-1-part-2) · [3. Model and app · Would changing arbitrary input text to lowercase reproduce the current backend exactly?](#lesson-7-5-1-part-3) · [Practice and answers](#lesson-7-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 26 of 33 in this chapter**
> 📍 Course step 128 of 579 · Current lesson 7.5.1
>
> **[Next → 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)**
>
> [← Previous · 7.5 Give each field a contract](README.md#give-each-field-a-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-1)

<!-- learning-navigation: end 7.5.1 top -->

</details>

<a id="lesson-7-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.1 / Steps 1–3 · Preserve meaning when cleaning text</strong></p>

<a id="lesson-7-5-1-step-1"></a>

## 1. Introduction: build intuition

Would deleting “not” leave “not subscribed” unchanged?

Decide which text differences matter before stripping or changing characters.

<a id="lesson-7-5-1-step-2"></a>

## 2. What it is and why it matters

A bag of words for delay reports may normalize case and split words. In 'not late', dropping the short word 'not' reverses the intended meaning. Choose a policy for punctuation, Unicode and stop words against the task. For a pretrained model use its trained tokenizer and normalization contract.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Normalize text only where the transformation preserves the distinction required by the task.

<a id="lesson-7-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.1 / Steps 4–5 · Work it out · Decide whether a text normalization preserves the meaning of a field</strong></p>

<a id="lesson-7-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

<a id="lesson-7-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would deleting “not” leave “not subscribed” unchanged?

**Worked reasoning.** It reverses the intended meaning. Check the purpose of the text before removing words or changing case.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>raw</code> | <code>&#x27;NOT late&#x27;</code> |
| Line 3 · <code>tokens</code> | <code>[&#x27;not&#x27;, &#x27;late&#x27;]</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

![Raw: NOT late; Tokens: not | late](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-1.py`. [Open the script](examples/7-5-1.py).

```python
import unicodedata
raw = 'NOT late'
tokens = unicodedata.normalize('NFC',raw).lower().split()
print(tokens)
print(tokens.count('late'))
```

Expected output

```text
['not', 'late']
1
```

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

<a id="lesson-7-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.1 / Steps 6–7 · Model and app · Would changing arbitrary input text to lowercase reproduce the current backend exactly?</strong></p>

<a id="lesson-7-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

No such rewrite is part of the frozen contract. Audit recognition of category names explicitly.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Decide which text differences matter before stripping or changing characters.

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

<a id="quiz-7-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Compare not damaged with damaged. Why would removing not be costly for a complaint classifier?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-1.md) · [Fresh retry](practice/7-5-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Decide which text differences matter before stripping or changing characters.

**Check your understanding.** Would changing arbitrary input text to lowercase reproduce the current backend exactly?

**Try it.** Would lowercasing an unfamiliar channel necessarily preserve its meaning? What should decide?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-1)

**You’re ready to continue when you can decide whether a text normalization preserves the meaning of a field** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.2 · Boolean Data](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true). There you will parse a yes-or-no field using its declared vocabulary.

<!-- learning-navigation: start 7.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 26 of 33 in this chapter**
> 📍 Course step 128 of 579 · Current lesson 7.5.1
>
> **[Next → 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)**
>
> [← Previous · 7.5 Give each field a contract](README.md#give-each-field-a-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-1.png)

<!-- learning-navigation: end 7.5.1 bottom -->
