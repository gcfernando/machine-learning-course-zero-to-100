<!-- node-id: 33.1; role: topic -->
# Count the parcels

**By the end of this unit, you can count events, positive outcomes and distinct customers separately.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → 33.1 Arithmetic, Measurement and Rates

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → 33.1 · Arithmetic, Measurement and Rates. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.1.st01** [Read a change on a number line](README.md#read-a-change-on-a-number-line)
2. **33.1.1** [Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units)

**Build on the parent lesson.** [33 · Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) introduces how to describe the same calls using a count and a fraction with named units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Count the parcels](#lesson-33-1-part-1) · [2. Work it out · Count events, positive outcomes and distinct customers separately](#lesson-33-1-part-2) · [3. From the saved model to the browser](#lesson-33-1-part-3) · [Practice and answers](#lesson-33-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 2 of 13 in this chapter**
> 📍 Course step 505 of 579 · Current lesson 33.1
>
> **[Next → 33.1.st01 Read a change on a number line](#read-a-change-on-a-number-line)**
>
> [← Previous · 33 A bridge into mathematics](../README.md#a-bridge-into-mathematics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1)

<!-- learning-navigation: end 33.1 top -->

</details>

<a id="lesson-33-1-part-1"></a>

<p class="lesson-band"><strong>Topic 33.1 / Steps 1–3 · Count the parcels</strong></p>

<a id="lesson-33-1-step-1"></a>

## 1. Introduction: build intuition

Imagine moving a bead each time you read a yes. A no leaves the bead in place. By the end you can count positives without accidentally counting every row as a yes.

<a id="lesson-33-1-step-2"></a>

## 2. What it is and why it matters

Counting visits each intended object once. Addition combines those counts. The target uses 1 for yes and 0 for no, so adding targets counts positives. Counting a call and counting a customer are different operations.

<a id="lesson-33-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Count event IDs to describe historical opportunities and customer IDs to describe distinct people. An exact replay in the raw table needs cleaning before either total supports training.

<a id="lesson-33-1-part-2"></a>

<p class="lesson-band"><strong>Topic 33.1 / Steps 4–5 · Work it out · Count events, positive outcomes and distinct customers separately</strong></p>

<a id="lesson-33-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first two records have the same customer and different event IDs. One outcome is positive. Both events count toward the denominator, even when the prior count is missing. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A customer can appear on two rows. Use this case to count events, positive outcomes and distinct customers separately.

**Worked reasoning.** Make a tally per row for events, per yes for positives, and once per new name for customers.

For outcomes 1, 0, 0, 1, move the bead to positions 1, 1, 1, 2. Compare each intermediate position, then compare the final 2 with the program’s running list. Starting at 1 would count an imaginary earlier positive.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    running = [sum(labels[:end]) for end in range(1, len(labels) + 1)]
    print("33.1 running subscriptions:", running)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

How many parcels will the driver collect? You only need to be able to point at one object at a time. Point to these marks and say a number for each one. Tray A has ● ●. Say “one, two.” Tray B has ● ● ●. Say “one, two, three.” The last number you say tells you how many parcels are on that tray. An empty tray holds zero parcels.

Start at two and count on once for each parcel on tray B. Three, four, five. We write this as `2 + 3 = 5`, read “two plus three equals five.” A number line puts these counts in order: **0 → 1 → 2 → 3 → 4 → 5**. Each arrow moves one parcel farther from zero.

![Tray A has two parcels and tray B has three.](../../assets/figures/33-math-bridge/01-arithmetic/tray.png)

Look at the left ends of the bars first. Both start at zero. The longer bar ends one parcel farther along.

From the course folder run `python 33-math-bridge/01-arithmetic/count.py`. The [completed script](count.py) contains these lines.

```python
tray_a = 2
tray_b = 3
print(tray_a)
print(tray_a + tray_b)
```

Your screen should show

```text
2
5
```

Each of the first two lines gives a number a name. The underscore joins words in a name. In Python the equals sign stores a value. The word `print` displays what is inside the round brackets. The plus sign adds the two counts. If Python reports an unknown name, compare its spelling with the first two lines. Try replacing 2 by 1. The total becomes 4.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>tray_a</code> | <code>2</code> |
| Line 2 · <code>tray_b</code> | <code>3</code> |
| Terminal · final line | <code>5</code> |

</details>

<a id="lesson-33-1-part-3"></a>

<p class="lesson-band"><strong>Topic 33.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-1-step-6"></a>

## 6. Show how to apply the concept to a model

The baseline numerator is a count of positive training outcomes. Repeated customers belong together when assigning groups, but distinct opportunities remain separate observations inside a group. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Each form submission asks about one opportunity. Sending the same request twice makes no change to the training count. You can compare the returned version and probability to check the scorer stayed fixed. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Counting visits each intended object once.

**Check your understanding.** What does a zero contribute to the numerator and denominator?

**Try it.** For the first three calls only, count positive outcomes, total events and distinct customers.

[Check the shared-project answers](../shared-project-answers.md#answer-33-1)

<a id="quiz-33-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A driver finds four parcels on one tray and two on the next. Change both counts. Show the total and say what the first printed number measures. Try it before opening the hint or answer.

<details><summary><strong>Optional hint</strong></summary>

Start at four and count two steps.

</details>

<details><summary><strong>Worked answer</strong></summary>

The first line of output is 4 parcels on the first tray. The next is 6 parcels in all. A total of 2 counts only the last tray.

</details>

<a id="retry"></a>

**Check your readiness.** Explain your result aloud and include its unit. If you got stuck, revisit the worked example above and try this case. Count an empty tray and a tray holding five parcels.

<details><summary><strong>Retry answer</strong></summary>

The first line is 0. The total is 5 parcels because everything is on the second tray.

</details>

**You’re ready to continue when you can count events, positive outcomes and distinct customers separately** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.1.st01 · Read a change on a number line](README.md#read-a-change-on-a-number-line). There you will calculate a signed change between two displayed probabilities in percentage points.

<!-- learning-navigation: start 33.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 2 of 13 in this chapter**
> 📍 Course step 505 of 579 · Current lesson 33.1
>
> **[Next → 33.1.st01 Read a change on a number line](#read-a-change-on-a-number-line)**
>
> [← Previous · 33 A bridge into mathematics](../README.md#a-bridge-into-mathematics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/tray.png)

<!-- learning-navigation: end 33.1 bottom -->
<!-- node-id: 33.1.st01; role: subtopic -->
## Read a change on a number line

**By the end of this unit, you can calculate a signed change between two displayed probabilities in percentage points.**

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.1 Arithmetic, Measurement and Rates](README.md#count-the-parcels) → 33.1.st01 Read a change on a number line

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.1 · Count the parcels](README.md#count-the-parcels) → 33.1.st01 · Read a change on a number line. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.1 · Arithmetic, Measurement and Rates](README.md#count-the-parcels) introduces how to count events, positive outcomes and distinct customers separately.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read a change on a number line](#lesson-33-1-st01-part-1) · [2. Work it out · Calculate a signed change between two displayed probabilities in percentage points](#lesson-33-1-st01-part-2) · [3. From the saved model to the browser](#lesson-33-1-st01-part-3) · [Practice and answers](#lesson-33-1-st01-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.1.st01 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 3 of 13 in this chapter**
> 📍 Course step 506 of 579 · Current lesson 33.1.st01
>
> **[Next → 33.1.1 Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units)**
>
> [← Previous · 33.1 Count the parcels](#count-the-parcels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-st01)

<!-- learning-navigation: end 33.1.st01 top -->

</details>

<a id="lesson-33-1-st01-part-1"></a>

<p class="lesson-band"><strong>Subtopic 33.1.st01 / Steps 1–3 · Read a change on a number line</strong></p>

<a id="lesson-33-1-st01-step-1"></a>

### 1. Introduction: build intuition

Imagine moving your finger on a number line from the displayed chance for a phone call with no earlier contacts to the chance at three earlier contacts. The estimate moves left. You’ll put a sign and a unit on that motion.

<a id="lesson-33-1-st01-step-2"></a>

### 2. What it is and why it matters

A signed change is the later or second quantity minus the starting quantity. A difference between percentages is measured in percentage points. A negative change describes a decrease; the final probability itself can still be positive.

<a id="lesson-33-1-st01-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use percentage points when comparing two probabilities displayed as percentages. Use a relative percentage change only when the question specifies the starting quantity as a reference. A change across constructed inputs describes model behavior and cannot establish the effect of contacting a real person.

<a id="lesson-33-1-st01-part-2"></a>

<p class="lesson-band"><strong>Subtopic 33.1.st01 / Steps 4–5 · Work it out · Calculate a signed change between two displayed probabilities in percentage points</strong></p>

<a id="lesson-33-1-st01-step-4"></a>

### 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The raw phone count on the first row is blank. Testing a known zero and a known three requires two deliberate probes. Treating the blank as an observed zero would blur the comparison. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Four constructed phone probes give about 34.84%, 33.00%, 31.22% and 29.49% for counts 0 to 3.](../../assets/figures/pre-call/phone-probes.png)

These four marks are model outputs for constructed requests. Counts 0 and 1 reach the dashed exercise line at 32%. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-33-1-st01-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Moving from 35% down to 30% gives 30 minus 35, or −5 percentage points. Use this case to calculate a signed change between two displayed probabilities in percentage points.

**Worked reasoning.** Reversing the direction gives +5 points.

Hold channel at phone. Score known counts 0 and 3. The starting estimate is 34.8396% and the ending estimate is 29.4899%. Subtract the former from the latter to get about −5.35 percentage points. Compute the difference before rounding individual displays.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)

    def phone_probability(count):
        request = dict(schema=SCHEMA, prior_contacts=count, channel="phone")
        return predict(model, request)["probability_subscribed"]

    percent = [100 * phone_probability(i) for i in range(4)]
    print("33.1.st01 percentage-point change, 0 to 3 contacts:", round(percent[3] - percent[0], 2))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

Did the shelf gain or lose parcels? Read the middle mark first. Zero means no change. Marks to its left describe a loss. If five parcels were present before a pickup and three are present afterward, count two steps down. The change is minus two parcels. The shelf still holds three.

![Inventory change in parcels. −2         −1          0          +1          +2. Lost two         No change          Gained two](../../assets/figures/33-math-bridge/01-arithmetic/change.png)

From the course folder run `python 33-math-bridge/01-arithmetic/change.py`. The [script](change.py) contains

```python
before = 5
after = 3
print(after - before)
```

It prints

```text
-2
```

The minus sign between names asks for subtraction. The minus sign in the output tells you the count went down. Swapping the two names would report the change in the opposite direction. Try changing after to 6. The output becomes 1.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.1.st01.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>before</code> | <code>5</code> |
| Line 2 · <code>after</code> | <code>3</code> |
| Terminal · final line | <code>-2</code> |

</details>

<a id="lesson-33-1-st01-part-3"></a>

<p class="lesson-band"><strong>Subtopic 33.1.st01 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-1-st01-step-6"></a>

### 6. Show how to apply the concept to a model

The two probes reuse one model and the same fitted scale. Neither changes a fitted coefficient. The signed difference summarizes these two evaluations. The calibration and action threshold are also fixed. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-1-st01-step-7"></a>

### 7. Show the complete client-application-to-model flow

The browser shows 34.8% and 29.5% respectively. Subtracting these rounded labels gives about −5.3 points. The larger-precision calculation in the program explains the slight difference. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-1-st01-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A signed change is the later or second quantity minus the starting quantity.

**Check your understanding.** Does −5.35 percentage points mean that the second probability is negative?

**Try it.** Reverse the order of the two probes. Give the sign, magnitude and unit of the change.

[Check the shared-project answers](../shared-project-answers.md#answer-33-1-st01)

<a id="quiz-33-1-st01"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> A shelf goes from two parcels to seven. Change the script and report both the new count and the change. Try it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Subtract the earlier count from the later count.

</details>

<details><summary><strong>Worked answer</strong></summary>

There are seven parcels and a gain of five. The script prints 5.

</details>

**Check your readiness.** Explain your result with its unit. If you got stuck, revisit the picture, then try this case. A shelf goes from six to four.

<details><summary><strong>Retry answer</strong></summary>

Four remain. The change is −2 parcels.

</details>

[Chapter](../README.md) · [Home](../../README.md)

**You’re ready to continue when you can calculate a signed change between two displayed probabilities in percentage points** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.1.1 · Compare Numbers With Meaningful Units](01-compare-units.md#compare-numbers-with-meaningful-units). There you will compare measurements only after identifying and reconciling their units.

<!-- learning-navigation: start 33.1.st01 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 3 of 13 in this chapter**
> 📍 Course step 506 of 579 · Current lesson 33.1.st01
>
> **[Next → 33.1.1 Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units)**
>
> [← Previous · 33.1 Count the parcels](#count-the-parcels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-st01)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/change.png)

<!-- learning-navigation: end 33.1.st01 bottom -->
