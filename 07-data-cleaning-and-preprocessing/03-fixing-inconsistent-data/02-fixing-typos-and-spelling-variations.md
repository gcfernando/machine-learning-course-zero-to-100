<!-- node-id: 7.3.2; role: section -->
# Constrain a spelling repair

**By the end of this unit, you can correct a known spelling variant while preserving evidence for unfamiliar values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.3 Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) → 7.3.2 Fixing Typos and Spelling Variations

**Build on the parent lesson.** [7.3 · Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) introduces how to standardize representations without changing what the original values mean.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Constrain a spelling repair](#lesson-7-3-2-part-1) · [2. Work it out · Correct a known spelling variant while preserving evidence for unfamiliar values](#lesson-7-3-2-part-2) · [3. Model and app · Should a new channel named post be silently rewritten as phone?](#lesson-7-3-2-part-3) · [Practice and answers](#lesson-7-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 16 of 33 in this chapter**
> 📍 Course step 118 of 579 · Current lesson 7.3.2
>
> **[Next → 7.3.3 Check values together](03-validating-data.md#check-values-together)**
>
> [← Previous · 7.3.1.1 Protect identifiers and literal codes](01-standardizing-formats.md#protect-identifiers-and-literal-codes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-2)

<!-- learning-navigation: end 7.3.2 top -->

</details>

<a id="lesson-7-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 7.3.2 / Steps 1–3 · Constrain a spelling repair</strong></p>

<a id="lesson-7-3-2-step-1"></a>

## 1. Introduction: build intuition

A documented alias can be mapped to its standard channel. Should a new channel named post be silently rewritten as phone?

Normalize spelling only under an explicit dictionary.

<a id="lesson-7-3-2-step-2"></a>

## 2. What it is and why it matters

An approved mapping connects STD and standard to the same service. An unfamiliar code could name a new service. Map known aliases deterministically and save original spelling. Send remaining values to review.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Correct a spelling only with a documented mapping. Record an unfamiliar value when several interpretations are plausible.

<a id="lesson-7-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 7.3.2 / Steps 4–5 · Work it out · Correct a known spelling variant while preserving evidence for unfamiliar values</strong></p>

<a id="lesson-7-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

<a id="lesson-7-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A documented alias can be mapped to its standard channel. Use this case to correct a known spelling variant while preserving evidence for unfamiliar values.

**Worked reasoning.** An unfamiliar word needs a separate rule or review. A guess could silently combine two real categories.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>aliases</code> | <code>{&#x27;std&#x27;: &#x27;standard&#x27;, &#x27;standard&#x27;: &#x27;standard&#x27;}</code> |
| Terminal · final line | <code>standrd review</code> |

</details>

**Run the miniature calculation.**

![STD → standard; standard → standard; standrd → review](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-2.py`. [Open the script](examples/7-3-2.py).

```python
aliases = {'std':'standard','standard':'standard'}
for raw in [' STD ','standard','standrd']:
    print(raw.strip(),aliases.get(raw.strip().lower(),'review'))
```

Expected output

```text
STD standard
standard standard
standrd review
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

<a id="lesson-7-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 7.3.2 / Steps 6–7 · Model and app · Should a new channel named post be silently rewritten as phone?</strong></p>

<a id="lesson-7-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

No. The saved encoding marks it unfamiliar and the UI explains that limitation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Record unmapped categories.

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

<a id="quiz-7-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add the approved alias st. Parse ST and STA. Why should the second remain unresolved?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-2.md) · [Fresh retry](practice/7-3-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Normalize spelling only under an explicit dictionary. Record unmapped categories.

**Check your understanding.** Should a new channel named post be silently rewritten as phone?

**Try it.** A channel arrives as “phne”. What evidence would justify mapping it to “phone”?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-3-2)

**You’re ready to continue when you can correct a known spelling variant while preserving evidence for unfamiliar values** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.3.3 · Validating Data](03-validating-data.md#check-values-together). There you will use field validation to distinguish permitted unknowns from impossible inputs.

<!-- learning-navigation: start 7.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 16 of 33 in this chapter**
> 📍 Course step 118 of 579 · Current lesson 7.3.2
>
> **[Next → 7.3.3 Check values together](03-validating-data.md#check-values-together)**
>
> [← Previous · 7.3.1.1 Protect identifiers and literal codes](01-standardizing-formats.md#protect-identifiers-and-literal-codes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-2.png)

<!-- learning-navigation: end 7.3.2 bottom -->
