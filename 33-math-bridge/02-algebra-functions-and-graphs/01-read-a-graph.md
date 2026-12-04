<!-- node-id: 33.2.1; role: section -->
# Read a graph and evaluate a function

**By the end of this unit, you can read which plotted inputs reach a chosen horizontal level.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.2 Algebra, Functions and Graphs](README.md#use-a-rule-with-a-changing-input) → 33.2.1 Read a Graph and Evaluate a Function

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.2 · Use a rule with a changing input](README.md#use-a-rule-with-a-changing-input) → 33.2.1 · Read a Graph and Evaluate a Function. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.2 · Algebra, Functions and Graphs](README.md#use-a-rule-with-a-changing-input) introduces how to read a plotted estimate together with the inputs that produced it.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read a graph and evaluate a function](#lesson-33-2-1-part-1) · [2. Work it out · Read which plotted inputs reach a chosen horizontal level](#lesson-33-2-1-part-2) · [3. From the saved model to the browser](#lesson-33-2-1-part-3) · [Practice and answers](#lesson-33-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 7 of 13 in this chapter**
> 📍 Course step 510 of 579 · Current lesson 33.2.1
>
> **[Next → 33.3 Read a compact calculation](../03-notation-and-language/README.md#read-a-compact-calculation)**
>
> [← Previous · 33.2 Use a rule with a changing input](README.md#use-a-rule-with-a-changing-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-2-1)

<!-- learning-navigation: end 33.2.1 top -->

</details>

<a id="lesson-33-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 33.2.1 / Steps 1–3 · Read a graph and evaluate a function</strong></p>

<a id="lesson-33-2-1-step-1"></a>

## 1. Introduction: build intuition

A reader asks which plotted phone estimates reach 32%. You can answer by laying a horizontal ruler at 32 and looking for marks above it. You’ll read both a value and a condition from a graph.

<a id="lesson-33-2-1-step-2"></a>

## 2. What it is and why it matters

A graph places input values along one axis and outputs along another. A horizontal reference line lets you compare several outputs with the same threshold. Here the plotted marks represent constructed model probes. The reference line is a reading exercise.

<a id="lesson-33-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use discrete marks for whole-number contact counts. A connecting curve might invite a reader to submit half a contact. Use an exact response instead of a rounded mark for a decision very close to a threshold.

<a id="lesson-33-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 33.2.1 / Steps 4–5 · Work it out · Read which plotted inputs reach a chosen horizontal level</strong></p>

<a id="lesson-33-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

Neither recorded phone row has a known count in this slice. The chart evaluates four clearly labeled probes so you can inspect the fitted function without altering those records. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Four constructed phone probes give about 34.84%, 33.00%, 31.22% and 29.49% for counts 0 to 3.](../../assets/figures/pre-call/phone-probes.png)

These four marks are model outputs for constructed requests. Counts 0 and 1 reach the dashed exercise line at 32%. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-33-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw a horizontal line through a selected percentage. Use this case to read which plotted inputs reach a chosen horizontal level.

**Worked reasoning.** Points on or above it qualify in your paper comparison. Drawing a line does not change the app’s actual policy.

Read left to right at counts 0, 1, 2, 3. The first two marks, 34.84% and 33.00%, lie above 32%. The other two lie below. The program uses the full-precision values for its comparison.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.2.1 count probes where the score reaches 32%:",
          [i for i, value in enumerate(percent) if value >= 32])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

Which orders fit into an eight-minute packing slot? Begin with the rule from [the topic](README.md). With three minutes of setup and two minutes per parcel, the outputs are 3, 5, 7 and 9 minutes for 0, 1, 2 and 3 parcels.

| Parcels in order | Estimated minutes |
|---|---|
| 0 | 3 |
| 1 | 5 |
| 2 | 7 |
| 3 | 9 |

An **axis** is a measuring line. The horizontal axis counts parcels and the vertical axis measures minutes. A **coordinate** names a point by its horizontal value first and vertical value second. `(2, 7)` means two parcels and seven minutes.

![The packing-rule graph has points (0,3), (1,5), (2,7) and (3,9), with parcel count horizontally and minutes vertically.](../../assets/figures/33-math-bridge/02-algebra-functions-and-graphs/packing-rule.png)

Start at 2 on the bottom axis. Move up to the circular mark and then across to 7 minutes. The legend names the plotted rule. A line joins the marks to show the relationship, and the allowed parcel counts here are whole numbers from zero through three.

The **intercept** is the vertical value at zero parcels, which is 3 minutes. The **slope** is the output increase divided by the input increase. Moving from one to two parcels raises time from five to seven minutes. Two extra minutes divided by one extra parcel gives a slope of two minutes per parcel.

Function notation `f(2) = 7` reads “f of two equals seven.” The letter f names this rule. An equation states equality. The inequality `f(x) <= 8` reads “f of x is at most eight.” Here x names the parcel count. Counts 0, 1 and 2 meet that condition. Count 3 produces nine minutes. Mathematics also writes ≤ for “at most” and ≥ for “at least.” A strict inequality such as `7 < 8` says seven is smaller than eight. In Python `==` checks equality.

A graph uses a **scale** to place its labels. Equal distances on a linear scale represent equal additions. Equal distances on the logarithmic scale below represent equal multiplications by ten. The labels 1, 10 and 100 are equally spaced on that log scale. Log scales of this kind require positive values.

![On the linear axis 1 and 10 lie close together compared with 100. On the log axis 1, 10 and 100 are equally spaced.](../../assets/figures/33-math-bridge/02-algebra-functions-and-graphs/scales.png)

Read the scale label before comparing gaps. A log gap from 10 to 100 describes the same factor as a gap from 1 to 10. It describes a larger numerical increase. The [symbol lesson](../03-notation-and-language/01-expand-symbols.md) explains the inverse relationship between powers and logarithms.

Applying a rule beyond its stated domain is **extrapolation**. Computing a time for 100 parcels is possible arithmetic, but this example provides no evidence that one person, one bench and a large order behave like orders of at most three parcels.

From the course folder, save the visible block as 33-math-bridge/02-algebra-functions-and-graphs/graph.py, or use the supplied [script](graph.py). Run `python 33-math-bridge/02-algebra-functions-and-graphs/graph.py`. It uses only Python's standard library.

```python
for parcels in [0, 1, 2, 3]:
    minutes = 3 + 2 * parcels
    print(parcels, minutes)
print(3 + 2 * 2 == 7)
print(3 + 2 * 3 <= 8)
```

Expected output

```text
0 3
1 5
2 7
3 9
True
False
```

A `for` loop repeats the indented lines once for each value in the square-bracketed list. The two names given to print are displayed on the same line. Read each line as parcel count followed by minutes. The last two lines check two claims. True confirms that two parcels give seven minutes. False shows that three parcels exceed eight minutes. If every row has the same time, check that the calculation is indented inside the loop. Try changing the slot from 8 to 9. The final comparison becomes True.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.2.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>0 3</code> |
| Terminal · final line | <code>False</code> |

</details>

<a id="lesson-33-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 33.2.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

The graph’s 32% reference is separate from the model’s actual 10% action threshold chosen on the policy cohort. Drawing the reference line does not select a new production policy. Check the saved threshold to learn the real action. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

For count 2 and phone the estimate lies below the chart’s 32% line, yet the app still displays contact. Its probability about 0.3122 exceeds the stored 0.1 threshold. Both observations can be correct. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A graph places input values along one axis and outputs along another.

**Check your understanding.** Why can a point below the chart’s dashed line still produce a contact action?

**Try it.** Choose a reading line at 30%. List the plotted counts that reach it without changing the app.

[Check the shared-project answers](../shared-project-answers.md#answer-33-2-1)

<a id="quiz-33-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A new rule estimates `minutes = 2 + 3 * parcels` for whole counts 0–3. Make the four-row table and sketch its points with labeled axes. Identify intercept and slope with units, then decide which counts fit a seven-minute slot. Explain why a claim about 50 parcels needs more evidence. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The output at zero gives setup time. Check each permitted count against seven.
</details>

[Worked answer](solutions/33-2-1.md) · [Fresh retry](practice/33-2-1.md)

**Ready to continue?** Check the essential results in the worked answer and explain what the values measure. If you needed help, revisit the hand example above, then attempt the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md)

[Research record](../../docs/math-language-sources.md)

**You’re ready to continue when you can read which plotted inputs reach a chosen horizontal level** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.3 · Notation and Mathematical Language](../03-notation-and-language/README.md#read-a-compact-calculation). There you will expand a compact sum into the individual outcomes it counts.

<!-- learning-navigation: start 33.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 7 of 13 in this chapter**
> 📍 Course step 510 of 579 · Current lesson 33.2.1
>
> **[Next → 33.3 Read a compact calculation](../03-notation-and-language/README.md#read-a-compact-calculation)**
>
> [← Previous · 33.2 Use a rule with a changing input](README.md#use-a-rule-with-a-changing-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-2-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/02-algebra-functions-and-graphs/packing-rule.png)

<!-- learning-navigation: end 33.2.1 bottom -->
