<!-- node-id: 33.1.1; role: section -->
# Compare numbers with meaningful units

**By the end of this unit, you can compare measurements only after identifying and reconciling their units.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.1 Arithmetic, Measurement and Rates](README.md#count-the-parcels) → 33.1.1 Compare Numbers With Meaningful Units

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.1 · Count the parcels](README.md#count-the-parcels) → 33.1.1 · Compare Numbers With Meaningful Units. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.1.1.1** [Read a share and a packing rate](01-compare-units.md#read-a-share-and-a-packing-rate)

**Build on the parent lesson.** [33.1 · Arithmetic, Measurement and Rates](README.md#count-the-parcels) introduces how to count events, positive outcomes and distinct customers separately.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Compare numbers with meaningful units](#lesson-33-1-1-part-1) · [2. Work it out · Compare measurements only after identifying and reconciling their units](#lesson-33-1-1-part-2) · [3. From the saved model to the browser](#lesson-33-1-1-part-3) · [Practice and answers](#lesson-33-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 4 of 13 in this chapter**
> 📍 Course step 507 of 579 · Current lesson 33.1.1
>
> **[Next → 33.1.1.1 Read a share and a packing rate](#read-a-share-and-a-packing-rate)**
>
> [← Previous · 33.1.st01 Read a change on a number line](README.md#read-a-change-on-a-number-line)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-1)

<!-- learning-navigation: end 33.1.1 top -->

</details>

<a id="lesson-33-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 33.1.1 / Steps 1–3 · Compare numbers with meaningful units</strong></p>

<a id="lesson-33-1-1-step-1"></a>

## 1. Introduction: build intuition

Two entries say 7 and 120. Which is longer? You need to know what they measure. Here one is a gap in days and the other is a duration in seconds. You’ll attach units before comparing values.

<a id="lesson-33-1-1-step-2"></a>

## 2. What it is and why it matters

A unit specifies how a quantity is measured. Timestamps identify instants; subtracting two instants gives elapsed time. A count of events describes how many and has no unit of time.

<a id="lesson-33-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Convert durations to the same unit before comparing them. Compare contact counts directly only if they count the same kind of event. Timestamps can support splitting records even though they are excluded from this form’s model inputs.

<a id="lesson-33-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 33.1.1 / Steps 4–5 · Work it out · Compare measurements only after identifying and reconciling their units</strong></p>

<a id="lesson-33-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |

The first opportunity is at midnight UTC on January 1 and the second on January 8. The 120 seconds on the first record measure the eventual contact duration. They do not measure the interval between opportunities. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One day is 24 hours, so two days is 48 hours. Use this case to compare measurements only after identifying and reconciling their units.

**Worked reasoning.** Hours express elapsed time. They cannot be put into a field counting earlier calls.

Count day boundaries from January 1 to January 8. There are seven. The program parses both timestamps, subtracts them and reads the difference in days. If you also want hours, multiply 7 days by 24 hours per day to get 168 hours.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    timestamps = [datetime.fromisoformat(r["prediction_time_utc"]) for r in rows]
    days = (timestamps[1] - timestamps[0]).days
    print("33.1.1 time between the first two opportunities, days:", days)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

Which order took longer to pack? A row runs across a table and describes one order. A column runs down and describes one kind of information. Read each number together with its unit, the name of the thing counted.

| Order | Packing time |
|---|---|
| A | 120 seconds |
| B | 4 minutes |

One minute has 60 seconds. Count two groups of 60 seconds to reach 120. That makes A's time two minutes. B took two minutes longer. Sharing the total of six minutes equally between two orders gives three minutes per order. This equal share is the **mean**.

![Order A takes two minutes and B takes four minutes.](../../assets/figures/33-math-bridge/01-arithmetic/minutes.png)

Both bars start at zero minutes. The second is twice as long. Comparing 120 directly with 4 would reverse your answer.

From the course folder run `python 33-math-bridge/01-arithmetic/times.py`. The [completed script](times.py) contains these lines.

```python
seconds_a = 120
minutes_a = seconds_a / 60
minutes_b = 4
print(minutes_a)
print((minutes_a + minutes_b) / 2)
```

Your screen should show

```text
2.0
3.0
```

The slash means divide. The inner round brackets make Python add the two times before dividing by two. The dot in 3.0 marks the decimal place. Here 3.0 is exactly three. Try changing 120 to 60. The mean becomes 2.5 minutes, halfway between two and three. If a sheet labels 120 as hours but the packing timer shows seconds, ask which unit is correct before saving a converted value.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>seconds_a</code> | <code>120</code> |
| Line 2 · <code>minutes_a</code> | <code>2</code> |
| Line 3 · <code>minutes_b</code> | <code>4</code> |
| Terminal · final line | <code>3.0</code> |

</details>

<a id="lesson-33-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 33.1.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Time units matter when checking whether earlier outcomes have arrived before the next group is used. Each outcome is available ten days after prediction here, beyond its seven-day observation window. The fitted predictor takes neither duration nor the timestamps. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form asks for a count. Typing 120 to represent seconds gives a valid-looking count, so a range check alone cannot catch the unit mistake. The labels and the input contract do part of the validation work. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A unit specifies how a quantity is measured.

**Check your understanding.** What does subtracting the first two prediction timestamps measure?

**Try it.** Convert that interval into hours and explain whether it belongs in the contact-count field.

[Check the shared-project answers](../shared-project-answers.md#answer-33-1-1)

<a id="quiz-33-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Order C took 180 seconds and D took five minutes. Convert C, identify the slower order, then run the changed program and interpret both lines. Try it before opening the hint or answer.

<details><summary><strong>Optional hint</strong></summary>

How many groups of 60 make 180?

</details>

<details><summary><strong>Worked answer</strong></summary>

C took 3 minutes. D took longer at 5 minutes. The lines show 3.0 minutes for C and 4.0 minutes per order on average. Dividing 185 by two mixes units.

</details>

<a id="retry"></a>

**Check your readiness.** Explain your result aloud and include its unit. If you got stuck, revisit the worked example above and try this case. E took 60 seconds and F took three minutes. Which took longer and what was the mean?

<details><summary><strong>Retry answer</strong></summary>

The output is 1.0 then 2.0. F took longer. Four total minutes shared across two orders gives two minutes per order.

</details>

**You’re ready to continue when you can compare measurements only after identifying and reconciling their units** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.1.1.1 · Read a share and a packing rate](01-compare-units.md#read-a-share-and-a-packing-rate). There you will distinguish a share of positive calls from a rate of calls per customer.

<!-- learning-navigation: start 33.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 4 of 13 in this chapter**
> 📍 Course step 507 of 579 · Current lesson 33.1.1
>
> **[Next → 33.1.1.1 Read a share and a packing rate](#read-a-share-and-a-packing-rate)**
>
> [← Previous · 33.1.st01 Read a change on a number line](README.md#read-a-change-on-a-number-line)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/minutes.png)

<!-- learning-navigation: end 33.1.1 bottom -->
<!-- node-id: 33.1.1.1; role: subsection -->
## Read a share and a packing rate

**By the end of this unit, you can distinguish a share of positive calls from a rate of calls per customer.**

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.1 Arithmetic, Measurement and Rates](README.md#count-the-parcels) → [33.1.1 Compare Numbers With Meaningful Units](01-compare-units.md#compare-numbers-with-meaningful-units) → 33.1.1.1 Read a share and a packing rate

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.1 · Count the parcels](README.md#count-the-parcels) → [33.1.1 · Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units) → 33.1.1.1 · Read a share and a packing rate. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.1.1 · Compare Numbers With Meaningful Units](01-compare-units.md#compare-numbers-with-meaningful-units) introduces how to compare measurements only after identifying and reconciling their units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read a share and a packing rate](#lesson-33-1-1-1-part-1) · [2. Work it out · Distinguish a share of positive calls from a rate of calls per customer](#lesson-33-1-1-1-part-2) · [3. From the saved model to the browser](#lesson-33-1-1-1-part-3) · [Practice and answers](#lesson-33-1-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.1.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 5 of 13 in this chapter**
> 📍 Course step 508 of 579 · Current lesson 33.1.1.1
>
> **[Next → 33.2 Use a rule with a changing input](../02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input)**
>
> [← Previous · 33.1.1 Compare numbers with meaningful units](#compare-numbers-with-meaningful-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-1-1)

<!-- learning-navigation: end 33.1.1.1 top -->

</details>

<a id="lesson-33-1-1-1-part-1"></a>

<p class="lesson-band"><strong>Subsection 33.1.1.1 / Steps 1–3 · Read a share and a packing rate</strong></p>

<a id="lesson-33-1-1-1-step-1"></a>

### 1. Introduction: build intuition

Suppose you hear that the answer is two. Is that two calls per customer, or two calls that led to subscription? You’ll distinguish a share from a per-customer rate by writing the denominator explicitly.

<a id="lesson-33-1-1-1-step-2"></a>

### 2. What it is and why it matters

A share is a part divided by its whole. A rate compares quantities that can have different units. Two subscriptions divided by four opportunities is a share of 0.5. Four opportunities divided by two customers gives 2 opportunities per customer.

<a id="lesson-33-1-1-1-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use a share for a question about the fraction of opportunities with an outcome. Use a per-customer rate to describe exposure. A zero denominator leaves either calculation undefined. Substituting zero would make a misleading claim.

<a id="lesson-33-1-1-1-part-2"></a>

<p class="lesson-band"><strong>Subsection 33.1.1.1 / Steps 4–5 · Work it out · Distinguish a share of positive calls from a rate of calls per customer</strong></p>

<a id="lesson-33-1-1-1-step-4"></a>

### 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The same two customer IDs recur in the first four lines of data. Counting the IDs once per row would give four customers and distort a per-customer rate. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-1-1-1-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two subscriptions in four calls give 2/4, or 50%. Use this case to distinguish a share of positive calls from a rate of calls per customer.

**Worked reasoning.** Four calls shared between two customers give 4/2, or two calls per customer. Say the denominator aloud each time.

Make a mark for each of the four calls, circle two positives and underline the two distinct customer names. The fraction is 2/4 = 50%. The event rate is 4/2 = 2 opportunities per customer. A call that did not lead to subscription stays in the share’s denominator.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.1.1.1 positive share:", sum(labels) / len(labels), "opportunities per customer:",
          len(rows) / len({r["customer_id"] for r in rows}))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

How many orders in a group finished on time? Read the count beside each bar first. Three orders were on time and one was late. Out of four in all, the on-time share is three quarters, written 3/4. Make 25 copies of this group and you would have 75 on-time orders among 100 orders. The word percent means out of one hundred. The on-time share is 75 percent.

![Three orders finished on time and one was late. The two bars show counts from zero.](../../assets/figures/33-math-bridge/01-arithmetic/share.png)

From the course folder run `python 33-math-bridge/01-arithmetic/share.py`. The [script](share.py) contains

```python
on_time = 3
total = 4
share = on_time / total
print(share)
print(share * 100)
print(total / 2)
```

It prints

```text
0.75
75.0
2.0
```

The star means multiply. The first line of output is the share. The second expresses it as a percentage. Suppose the four orders took two hours in all. The final division gives a rate of two orders per hour. This rate measures work completed per unit of time. If all four had finished on time, the share would rise from 75 to 100 percent, a difference of 25 percentage points. A group with zero orders has no defined on-time share because division by zero is undefined.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.1.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>on_time</code> | <code>3</code> |
| Line 2 · <code>total</code> | <code>4</code> |
| Line 3 · <code>share</code> | <code>0.75</code> |
| Terminal · final line | <code>2.0</code> |

</details>

<a id="lesson-33-1-1-1-part-3"></a>

<p class="lesson-band"><strong>Subsection 33.1.1.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-1-1-1-step-6"></a>

### 6. Show how to apply the concept to a model

Training uses a per-opportunity target. Replacing it with opportunities per customer changes the prediction task. The held-out group also has repeated calls within customers, which matters when measuring uncertainty. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-1-1-1-step-7"></a>

### 7. Show the complete client-application-to-model flow

The displayed chance for 1/email concerns one possible subscription in the following seven days. The browser does not display a count of expected contacts per customer. The target and its time window belong in the result label. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-1-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A share is a part divided by its whole.

**Check your understanding.** Which of 50% and 2 opportunities per customer can you interpret as a share?

**Try it.** For the two email rows alone, compute both quantities and name each denominator.

[Check the shared-project answers](../shared-project-answers.md#answer-33-1-1-1)

<a id="quiz-33-1-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Six orders finished in three hours. Three finished on time. Report the on-time percentage and the overall rate. Change the final divisor to the actual hours. Try it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Use all orders for the percentage denominator and all hours for the rate denominator.

</details>

<details><summary><strong>Worked answer</strong></summary>

3 divided by 6 gives 0.5. Multiplying by 100 gives 50 percent. 6 orders divided by 3 hours gives 2 orders per hour. The same rate can accompany different on-time percentages.

</details>

**Check your readiness.** Explain your result with its unit. If you got stuck, revisit the picture, then try this case. Two of eight orders finished on time, and the eight took two hours.

<details><summary><strong>Retry answer</strong></summary>

25 percent finished on time. The overall rate was 4 orders per hour.

</details>

[Return to the first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/README.md) · [Chapter](../README.md) · [Home](../../README.md)

**You’re ready to continue when you can distinguish a share of positive calls from a rate of calls per customer** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.2 · Algebra, Functions and Graphs](../02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input). There you will read a plotted estimate together with the inputs that produced it.

<!-- learning-navigation: start 33.1.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 5 of 13 in this chapter**
> 📍 Course step 508 of 579 · Current lesson 33.1.1.1
>
> **[Next → 33.2 Use a rule with a changing input](../02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input)**
>
> [← Previous · 33.1.1 Compare numbers with meaningful units](#compare-numbers-with-meaningful-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-1-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/share.png)

<!-- learning-navigation: end 33.1.1.1 bottom -->
