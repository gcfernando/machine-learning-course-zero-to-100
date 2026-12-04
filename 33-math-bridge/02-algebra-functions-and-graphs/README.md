<!-- node-id: 33.2; role: topic -->
# Use a rule with a changing input

**By the end of this unit, you can read a plotted estimate together with the inputs that produced it.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → 33.2 Algebra, Functions and Graphs

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → 33.2 · Algebra, Functions and Graphs. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.2.1** [Read a graph and evaluate a function](01-read-a-graph.md#read-a-graph-and-evaluate-a-function)

**Build on the parent lesson.** [33 · Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) introduces how to describe the same calls using a count and a fraction with named units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Use a rule with a changing input](#lesson-33-2-part-1) · [2. Work it out · Read a plotted estimate together with the inputs that produced it](#lesson-33-2-part-2) · [3. From the saved model to the browser](#lesson-33-2-part-3) · [Practice and answers](#lesson-33-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 6 of 13 in this chapter**
> 📍 Course step 509 of 579 · Current lesson 33.2
>
> **[Next → 33.2.1 Read a graph and evaluate a function](01-read-a-graph.md#read-a-graph-and-evaluate-a-function)**
>
> [← Previous · 33.1.1.1 Read a share and a packing rate](../01-arithmetic/01-compare-units.md#read-a-share-and-a-packing-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-2)

<!-- learning-navigation: end 33.2 top -->

</details>

<a id="lesson-33-2-part-1"></a>

<p class="lesson-band"><strong>Topic 33.2 / Steps 1–3 · Use a rule with a changing input</strong></p>

<a id="lesson-33-2-step-1"></a>

## 1. Introduction: build intuition

Imagine setting a dial marked prior contacts and reading a number on a display. For the same channel and frozen model, returning the dial to its earlier position gives the same estimate. You’ll read that relationship as a function.

<a id="lesson-33-2-step-2"></a>

## 2. What it is and why it matters

A function is a rule that assigns one output to each allowed input. Let f(c) denote the model’s subscription probability for a phone call with c known prior contacts. Here c is a nonnegative whole count. Values of f are probabilities between 0 and 1.

<a id="lesson-33-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use a function to describe how a fixed rule responds to an input. Record the fixed conditions: here channel, model version and preprocessing. A deterministic prediction does not mean an individual customer’s eventual choice is determined.

<a id="lesson-33-2-part-2"></a>

<p class="lesson-band"><strong>Topic 33.2 / Steps 4–5 · Work it out · Read a plotted estimate together with the inputs that produced it</strong></p>

<a id="lesson-33-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The table has blank counts for both phone rows. A blank is handled by a missing-value rule. It is not a point at count zero. Construct separate known-count probes to explore the dial. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Four constructed phone probes give about 34.84%, 33.00%, 31.22% and 29.49% for counts 0 to 3.](../../assets/figures/pre-call/phone-probes.png)

These four marks are model outputs for constructed requests. Counts 0 and 1 reach the dashed exercise line at 32%. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-33-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Locate the highest plotted point and follow its marks back to the count and channel. Use this case to read a plotted estimate together with the inputs that produced it.

**Worked reasoning.** A percentage alone cannot tell you which request produced it.

Hold phone fixed and evaluate at counts 0, 1, 2 and 3. The measured percentages rounded to two decimals are 34.84, 33.00, 31.22 and 29.49. The bridge program calls the saved scorer each time. Count 3 is an input and 29.49% is an output.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.2 function values for counts 0, 1, 2 and 3:", [round(x, 2) for x in percent])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

How long might packing two parcels take? You need addition, multiplication and units from [the arithmetic bridge](../01-arithmetic/01-compare-units.md). A packing team proposes a rule with three minutes of setup and two more minutes per parcel. For two parcels, first multiply two minutes by two to get four minutes. Add three minutes of setup to get seven minutes.

A **variable** is a name for a value that may change. Here `parcels` can be 0, 1, 2 or 3. These allowed inputs form the **domain** for this small example. The setup time 3 is a **constant** while we use this rule. A **function** assigns one output to each permitted input. Different inputs may share an output, but one input cannot have two outputs under the same function.

![Two parcels pass through the rule three plus two times input, producing seven minutes.](../../assets/figures/33-math-bridge/02-algebra-functions-and-graphs/rule-machine.png)

Start at the top box with two parcels. Follow the arrows through the calculation to the result of seven minutes. A project can compare this estimate with actual packing times later. The numbers here describe a proposed synthetic rule.

We can write `time = 3 + 2 × parcels`, read “time equals three plus two times parcels.” Putting a value in place of its name is **substitution**. Replace parcels by 2, giving `3 + 2 × 2 = 7`. Multiply before adding. Parentheses can change the order, as in `(3 + 2) × 2 = 10`.

From the course folder, save the visible block as 33-math-bridge/02-algebra-functions-and-graphs/rule.py, or use the supplied [script](rule.py). Run `python 33-math-bridge/02-algebra-functions-and-graphs/rule.py`. It uses only Python's standard library.

```python
parcels = 2
minutes = 3 + 2 * parcels
print(parcels)
print(minutes)
```

Expected output

```text
2
7
```

The first line stores the input. The second calculates the time and stores it. A star is Python's multiplication sign. In Python a single equals sign stores a value. In a written mathematical equation it states equality. The last two lines display the input and calculated output. If Python reports an unknown name, run the assignment first and compare the spelling. Try changing the input to 1. The output time becomes 5 minutes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>parcels</code> | <code>2</code> |
| Line 2 · <code>minutes</code> | <code>7</code> |
| Terminal · final line | <code>7</code> |

</details>

<a id="lesson-33-2-part-3"></a>

<p class="lesson-band"><strong>Topic 33.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-2-step-6"></a>

## 6. Show how to apply the concept to a model

A complete model function includes preprocessing, classifier and calibration. These must stay fitted and fixed for the table to describe one rule. Comparing with a hand-drawn straight line across the four points would introduce a new approximation. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Try count 2 and phone. The client sends an integer, the backend validates and scores it, and the browser rounds the result to 31.2%. Returning to count 3 returns the earlier 29.5% display. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A function is a rule that assigns one output to each allowed input.

**Check your understanding.** What must stay fixed for f(2) to have a single meaning here?

**Try it.** Using the four measured probes, identify the largest estimate and give its count, channel and unit.

[Check the shared-project answers](../shared-project-answers.md#answer-33-2)

<a id="quiz-33-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A different packing bench has four minutes of setup and needs three minutes per parcel. For two parcels, write the calculation in order, change the script, and report both printed numbers with their meaning. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Calculate the per-parcel work first, then add setup.
</details>

[Worked answer](solutions/33-2.md) · [Fresh retry](practice/33-2.md)

**Ready to continue?** Check the essential results in the worked answer and explain what the values measure. If you needed help, revisit the hand example above, then attempt the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md)

[Research record](../../docs/math-language-sources.md)

**You’re ready to continue when you can read a plotted estimate together with the inputs that produced it** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.2.1 · Read a Graph and Evaluate a Function](01-read-a-graph.md#read-a-graph-and-evaluate-a-function). There you will read which plotted inputs reach a chosen horizontal level.

<!-- learning-navigation: start 33.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 6 of 13 in this chapter**
> 📍 Course step 509 of 579 · Current lesson 33.2
>
> **[Next → 33.2.1 Read a graph and evaluate a function](01-read-a-graph.md#read-a-graph-and-evaluate-a-function)**
>
> [← Previous · 33.1.1.1 Read a share and a packing rate](../01-arithmetic/01-compare-units.md#read-a-share-and-a-packing-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-2)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/02-algebra-functions-and-graphs/rule-machine.png)

<!-- learning-navigation: end 33.2 bottom -->
