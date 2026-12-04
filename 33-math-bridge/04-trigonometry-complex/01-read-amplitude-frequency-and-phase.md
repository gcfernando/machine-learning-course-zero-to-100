<!-- node-id: 33.4.1; role: section -->
# Read amplitude,frequency and phase

**By the end of this unit, you can read a cycle’s period and relate it to the location of a peak.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.4 Trigonometry and Complex Numbers](README.md#use-angles-and-complex-coordinates) → 33.4.1 Read a Periodic Signal

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.4 · Use angles and complex coordinates](README.md#use-angles-and-complex-coordinates) → 33.4.1 · Read a Periodic Signal. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.4 · Trigonometry and Complex Numbers](README.md#use-angles-and-complex-coordinates) introduces how to represent a repeating weekly position with a pair of circle coordinates.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read amplitude,frequency and phase](#lesson-33-4-1-part-1) · [2. Work it out · Read a cycle’s period and relate it to the location of a peak](#lesson-33-4-1-part-2) · [3. From the saved model to the browser](#lesson-33-4-1-part-3) · [Practice and answers](#lesson-33-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 11 of 13 in this chapter**
> 📍 Course step 514 of 579 · Current lesson 33.4.1
>
> **[Next → 33.5 Check the logic behind a claim](../05-reasoning-proof/README.md#check-the-logic-behind-a-claim)**
>
> [← Previous · 33.4 Use angles and complex coordinates](README.md#use-angles-and-complex-coordinates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-4-1)

<!-- learning-navigation: end 33.4.1 top -->

</details>

<a id="lesson-33-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 33.4.1 / Steps 1–3 · Read amplitude,frequency and phase</strong></p>

<a id="lesson-33-4-1-step-1"></a>

## 1. Introduction: build intuition

Suppose you put a pointer on a weekly dial and watch only how high its tip rises. It goes up, crosses the middle, goes down and comes back. You’ll distinguish the height, repetition time and starting position.

<a id="lesson-33-4-1-step-2"></a>

## 2. What it is and why it matters

Amplitude is the distance from the middle to a peak. Period is the time for one full cycle. Frequency is cycles per unit time. Phase is a position within the cycle relative to a chosen start. A weekly sine probe with amplitude 1 has period 7 days and frequency 1/7 cycle per day.

<a id="lesson-33-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use this language for an observed or deliberately modeled repeating signal. Two Wednesdays alone cannot show that customer subscriptions follow a weekly wave. A mathematical probe can illustrate the concept without turning it into a claim about customer behavior.

<a id="lesson-33-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 33.4.1 / Steps 4–5 · Work it out · Read a cycle’s period and relate it to the location of a peak</strong></p>

<a id="lesson-33-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |

The two observed Wednesdays share a weekday but have different binary outcomes. A smooth wave drawn through the dates would add structure the two outcomes do not establish. The lesson therefore labels the wave below as constructed. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a sine wave starting at zero and rising, the first peak is one quarter of a period later. Use this case to read a cycle’s period and relate it to the location of a peak.

**Worked reasoning.** If the period doubles, the time to that peak doubles as well.

Start a constructed cycle at height zero. At times 0, 1.75, 3.5, 5.25 and 7 days, the heights are about 0, 1, 0, −1 and 0. The Python check computes sin(2π × day / 7). Finite precision may display a signed zero at the last point. These heights have no probability unit.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.4.1 seven-day phase probe:",
          [round(math.sin(2 * math.pi * day / 7), 6) for day in [0, 1.75, 3.5, 5.25, 7]])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How often does a signal repeat? Define y(t)=2sin(2pi t),with t in seconds. Its amplitude is2 signal units,frequency1cycle/second and period1second. At t=0,.25,.5,.75,1 it has values0,2,0,-2,0. A phase shift moves the cycle without changing amplitude or frequency. A cosine is a sine shifted by pi/2.

For general A sin(2pi f t+phase),A scales amplitude,f counts cycles per second and phase is an angle in radians. A complex exponential exp(j*angle) has cosine and sine as its real/imaginary parts. Sampling only once per cycle can hide the oscillation. The next audio chapter introduces sampling constraints and Fourier decomposition.

![Amplitude2units. Frequency1Hz. Samples0,2,0,-2,0. Period1second.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.4.1.py), or save the following complete code at that path. Run `python 33-math-bridge/04-trigonometry-complex/examples/33.4.1.py`.

```python
import math
amplitude,frequency,phase = 2.,1.,0.
times = [0.,.25,.5,.75,1.]
values = [amplitude*math.sin(2*math.pi*frequency*t+phase) for t in times]
print([round(value,6) for value in values])
print("period seconds",1/frequency)
```

Expected output

```text
[0.0, 2.0, 0.0, -2.0, -0.0]
period seconds 1.0
```

**Read the result.** The samples rise to 2, fall to −2 and return to approximately zero after one second. The peak size is the amplitude; the time for a complete cycle is the period.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>amplitude</code> | <code>2</code> |
| Line 2 · <code>frequency</code> | <code>1</code> |
| Line 4 · <code>values</code> | <code>[0, 2, 2.44929e-16, -2, -4.89859e-16]</code> |
| Terminal · final line | <code>period seconds 1.0</code> |

</details>

<a id="lesson-33-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 33.4.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

A value of −1 can be a valid sine coordinate. It cannot itself be a subscription probability. The current model needs no sine transformation, and its scored probability remains between zero and one. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The local application validates a nonnegative whole contact count. The constructed probe day 1.75 is perfectly meaningful on the time axis and invalid as a count. Keep the cycle calculation offline and send only the original count and channel for a prediction. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Amplitude is the distance from the middle to a peak.

**Check your understanding.** If the period doubles to 14 days, what happens to frequency?

**Try it.** For that deliberately slower cycle, give the time of the first peak and identify which field in the original app changes.

[Check the shared-project answers](../shared-project-answers.md#answer-33-4-1)

<a id="quiz-33-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use amplitude3 with unchanged frequency and phase. Report the five samples and period. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.4.1.md) · [Fresh retry](practice/33.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

![A sine wave from0to1second,with samples0,2,0,-2,0at quarter-second intervals.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/signal.png)

Look first at the two-unit peak at.25seconds. One full cycle takes one second.

**You’re ready to continue when you can read a cycle’s period and relate it to the location of a peak** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.5 · Reasoning and Proof](../05-reasoning-proof/README.md#check-the-logic-behind-a-claim). There you will distinguish a supported example from a universal claim.

<!-- learning-navigation: start 33.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 11 of 13 in this chapter**
> 📍 Course step 514 of 579 · Current lesson 33.4.1
>
> **[Next → 33.5 Check the logic behind a claim](../05-reasoning-proof/README.md#check-the-logic-behind-a-claim)**
>
> [← Previous · 33.4 Use angles and complex coordinates](README.md#use-angles-and-complex-coordinates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-4-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.1.png)

<!-- learning-navigation: end 33.4.1 bottom -->
