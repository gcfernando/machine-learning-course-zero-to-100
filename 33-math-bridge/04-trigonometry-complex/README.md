<!-- node-id: 33.4; role: topic -->
# Use angles and complex coordinates

**By the end of this unit, you can represent a repeating weekly position with a pair of circle coordinates.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → 33.4 Trigonometry and Complex Numbers

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → 33.4 · Trigonometry and Complex Numbers. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.4.1** [Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)

**Build on the parent lesson.** [33 · Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) introduces how to describe the same calls using a count and a fraction with named units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Use angles and complex coordinates](#lesson-33-4-part-1) · [2. Work it out · Represent a repeating weekly position with a pair of circle coordinates](#lesson-33-4-part-2) · [3. From the saved model to the browser](#lesson-33-4-part-3) · [Practice and answers](#lesson-33-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 10 of 13 in this chapter**
> 📍 Course step 513 of 579 · Current lesson 33.4
>
> **[Next → 33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)**
>
> [← Previous · 33.3.1 Read symbols and expand compact expressions](../03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-4)

<!-- learning-navigation: end 33.4 top -->

</details>

<a id="lesson-33-4-part-1"></a>

<p class="lesson-band"><strong>Topic 33.4 / Steps 1–3 · Use angles and complex coordinates</strong></p>

<a id="lesson-33-4-step-1"></a>

## 1. Introduction: build intuition

Think of a weekly wall clock. Two appointments a week apart sit in the same position on its circle even though the calendar dates differ. You’ll represent a repeating position with two numbers.

<a id="lesson-33-4-step-2"></a>

## 2. What it is and why it matters

An angle measures a turn. In radians, one full turn is 2π, where π is the ratio of a circle’s circumference to its diameter. On a circle of radius one, cosine gives the horizontal coordinate and sine gives the vertical coordinate. A complex number can store the same pair as x + iy, where i² = −1.

<a id="lesson-33-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use a circular representation for a genuinely periodic variable such as weekday. It places Sunday next to Monday. An ID or a count of prior contacts has no such wraparound. A timestamp can still be valuable for splitting even when weekday is excluded from a model.

<a id="lesson-33-4-part-2"></a>

<p class="lesson-band"><strong>Topic 33.4 / Steps 4–5 · Work it out · Represent a repeating weekly position with a pair of circle coordinates</strong></p>

<a id="lesson-33-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |

The first two prediction timestamps are January 1 and 8, 2025, both Wednesdays. Their dates are different, but a proposed day-of-week encoding would give the same point for both. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Place a mark for one weekday on a circle with seven equal steps. Use this case to represent a repeating weekly position with a pair of circle coordinates.

**Worked reasoning.** Move seven steps and you return to that same mark and the same coordinate pair.

Number weekdays from Monday = 0 through Sunday = 6. Wednesday is 2/7 of a turn from Monday. Its angle is 2π × 2/7. The code computes (cosine, sine), about (−0.2225, 0.9749), for each Wednesday. At Monday the angle is 0 and the point is (1, 0).

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    weekdays = [time.weekday() for time in timestamps[:2]]
    angles = [2 * math.pi * day / 7 for day in weekdays]
    print("33.4 weekday indices:", weekdays, "cycle coordinates:",
          [(round(math.cos(a), 4), round(math.sin(a), 4)) for a in angles])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Where does a point lie on a rotating unit circle? A full turn measures2pi radians. At angle zero,the point is[1,0];at pi/2 it is[0,1]. Cosine supplies the horizontal coordinate and sine the vertical one. A radian measures arc length divided by radius,so the unit-circle arc length equals its angle.

A complex number a+bj stores a real coordinate a and imaginary coordinate b,with j squared equal to minus one. Its magnitude is the distance from zero;its argument is the angle. Multiplying by j turns a point by pi/2. Complex exponentials combine rotation and amplitude,a foundation for Fourier analysis. Begin with the coordinate picture before compact signal notation.

![Full turn2pi radians. Quarter turnpi/2. Complex exp(j*pi/2). Coordinates[0,1],magnitude1.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.4.py), or save the following complete code at that path. Run `python 33-math-bridge/04-trigonometry-complex/examples/33.4.py`.

```python
import math,cmath
angle = math.pi/2
point = cmath.exp(1j*angle)
print(round(point.real,6),round(point.imag,6),round(abs(point),6))
z = 3+4j
print(abs(z), z*1j)
```

Expected output

```text
0.0 1.0 1.0
5.0 (-4+3j)
```

**Read the result.** The complex point with components 3 and 4 lies five units from the origin. A quarter turn preserves that distance and moves the coordinates to −4 and 3.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>angle</code> | <code>1.5708</code> |
| Terminal · final line | <code>5.0 (-4+3j)</code> |

</details>

<a id="lesson-33-4-part-3"></a>

<p class="lesson-band"><strong>Topic 33.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-4-step-6"></a>

## 6. Show how to apply the concept to a model

This is an offline exploration using a field available in the source. The frozen model has columns for count and channel only. To evaluate weekday as an additional feature you would need a new training pipeline and a later evaluation design. These two equal points supply no evidence of an improvement. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The current form has no weekday input. Sending an extra weekday field fails validation; putting a weekday number in the count field would change its meaning. The two Wednesday rows can already be scored from their permitted fields. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An angle measures a turn.

**Check your understanding.** Why can two different dates have identical circle coordinates?

**Try it.** Find the circle coordinates for Monday, then predict whether next Monday changes the pair.

[Check the shared-project answers](../shared-project-answers.md#answer-33-4)

<a id="quiz-33-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use angle pi. Report real/imaginary coordinates and magnitude. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.4.md) · [Fresh retry](practice/33.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md)

**You’re ready to continue when you can represent a repeating weekly position with a pair of circle coordinates** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.4.1 · Read a Periodic Signal](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase). There you will read a cycle’s period and relate it to the location of a peak.

<!-- learning-navigation: start 33.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 10 of 13 in this chapter**
> 📍 Course step 513 of 579 · Current lesson 33.4
>
> **[Next → 33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)**
>
> [← Previous · 33.3.1 Read symbols and expand compact expressions](../03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-4)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.png)

<!-- learning-navigation: end 33.4 bottom -->
