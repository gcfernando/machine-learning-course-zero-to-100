<!-- node-id: 33.3; role: topic -->
# Read a compact calculation

**By the end of this unit, you can expand a compact sum into the individual outcomes it counts.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → 33.3 Notation and Mathematical Language

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → 33.3 · Notation and Mathematical Language. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.3.1** [Read symbols and expand compact expressions](01-expand-symbols.md#read-symbols-and-expand-compact-expressions)

**Build on the parent lesson.** [33 · Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) introduces how to describe the same calls using a count and a fraction with named units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read a compact calculation](#lesson-33-3-part-1) · [2. Work it out · Expand a compact sum into the individual outcomes it counts](#lesson-33-3-part-2) · [3. From the saved model to the browser](#lesson-33-3-part-3) · [Practice and answers](#lesson-33-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 8 of 13 in this chapter**
> 📍 Course step 511 of 579 · Current lesson 33.3
>
> **[Next → 33.3.1 Read symbols and expand compact expressions](01-expand-symbols.md#read-symbols-and-expand-compact-expressions)**
>
> [← Previous · 33.2.1 Read a graph and evaluate a function](../02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-3)

<!-- learning-navigation: end 33.3 top -->

</details>

<a id="lesson-33-3-part-1"></a>

<p class="lesson-band"><strong>Topic 33.3 / Steps 1–3 · Read a compact calculation</strong></p>

<a id="lesson-33-3-step-1"></a>

## 1. Introduction: build intuition

A colleague writes a short formula where you would have written a sentence for each call. You’ll translate ordinary counting into compact notation and back again.

<a id="lesson-33-3-step-2"></a>

## 2. What it is and why it matters

A symbol is a named placeholder. Write y for an observed outcome, using 1 for yes and 0 for no. A small index tells you which call is meant, so y₁ is the first outcome. A sum adds those named values.

<a id="lesson-33-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use notation when operations repeat, especially across many records. For four records, the expanded addition is an excellent check. An expression without a definition of its index set can silently refer to the wrong calls.

<a id="lesson-33-3-part-2"></a>

<p class="lesson-band"><strong>Topic 33.3 / Steps 4–5 · Work it out · Expand a compact sum into the individual outcomes it counts</strong></p>

<a id="lesson-33-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The four chronological dates are not in increasing order in the file slice. Here the subscript refers to source order, not to calendar rank. Changing the indexing convention mid-calculation can attach a result to the wrong event. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write 1 + 0 + 1 in place of a sum over three illustrative outcomes. Use this case to expand a compact sum into the individual outcomes it counts.

**Worked reasoning.** The result is two positive events. The sum counts positives, not rows.

In source order write y₁ = 1, y₂ = 0, y₃ = 0 and y₄ = 1. Expand the sum as 1 + 0 + 0 + 1 = 2. The bridge program prints the expanded expression. The four named events stay in the same order.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.3 expanded sum:", " + ".join(str(y) for y in labels), "=", sum(labels))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

How many parcels are in two boxes? You need the arithmetic bridge and [a changing input](../02-algebra-functions-and-graphs/README.md). One box holds two parcels, the other three. Count two, then continue three, four, five. A shorter way to record the same work is `total = 2 + 3`.

![The first box has two parcels, the second has three, and two plus three gives five parcels.](../../assets/figures/33-math-bridge/03-notation-and-language/sum.png)

Read the two box counts before the total. The plus sign tells you to combine their counts. An **expression** such as `2 + 3` describes a calculation. An **equation** such as `2 + 3 = 5` states that two expressions have the same value. Names allow us to describe new inputs without rewriting the instructions. Later a learning algorithm will use compact symbols to describe calculations over many examples.

From the course folder, save the visible block as 33-math-bridge/03-notation-and-language/sum.py, or use the supplied [script](sum.py). Run `python 33-math-bridge/03-notation-and-language/sum.py`. It uses only Python's standard library.

```python
first_box = 2
second_box = 3
total = first_box + second_box
print(first_box)
print(total)
```

Expected output

```text
2
5
```

The first two lines store the box counts. The third adds their values. The first print inspects one input, while the second checks the total. If the total looks wrong, inspect both box values before changing the addition. Try changing second_box to 4. The total becomes 6 parcels. Printed values acquire their meaning from the names and units in the task.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>first_box</code> | <code>2</code> |
| Line 2 · <code>second_box</code> | <code>3</code> |
| Line 3 · <code>total</code> | <code>5</code> |
| Terminal · final line | <code>5</code> |

</details>

<a id="lesson-33-3-part-3"></a>

<p class="lesson-band"><strong>Topic 33.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-3-step-6"></a>

## 6. Show how to apply the concept to a model

When describing training, a sum over training targets excludes future cohorts. Define the set before expanding the formula. Identical arithmetic over a different group yields a different baseline and may leak future outcomes. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A new request has features but its y is still unknown. Score 1/email and observe the returned estimate. Adding an observed y field to the payload would violate the API contract. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A symbol is a named placeholder.

**Check your understanding.** In this unit, what does the subscript in y₃ identify?

**Try it.** Write the expanded expression for the first three outcomes, then give its total and unit.

[Check the shared-project answers](../shared-project-answers.md#answer-33-3)

<a id="quiz-33-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Two new boxes contain four and six parcels. Write an expression using names, run the changed program and interpret both lines. Explain how you would check an unexpectedly large total. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Check each input before the total.
</details>

[Worked answer](solutions/33-3.md) · [Fresh retry](practice/33-3.md)

**Ready to continue?** Check the essential results in the worked answer and explain what the values measure. If you needed help, revisit the hand example above, then attempt the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md)

[Research record](../../docs/math-language-sources.md)

**You’re ready to continue when you can expand a compact sum into the individual outcomes it counts** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.3.1 · Read Symbols and Expand Compact Expressions](01-expand-symbols.md#read-symbols-and-expand-compact-expressions). There you will compute a mean by identifying the numerator and denominator separately.

<!-- learning-navigation: start 33.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 8 of 13 in this chapter**
> 📍 Course step 511 of 579 · Current lesson 33.3
>
> **[Next → 33.3.1 Read symbols and expand compact expressions](01-expand-symbols.md#read-symbols-and-expand-compact-expressions)**
>
> [← Previous · 33.2.1 Read a graph and evaluate a function](../02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-3)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/03-notation-and-language/sum.png)

<!-- learning-navigation: end 33.3 bottom -->
