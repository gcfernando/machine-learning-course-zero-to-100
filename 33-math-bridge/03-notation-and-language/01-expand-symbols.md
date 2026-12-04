<!-- node-id: 33.3.1; role: section -->
# Read symbols and expand compact expressions

**By the end of this unit, you can compute a mean by identifying the numerator and denominator separately.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.3 Notation and Mathematical Language](README.md#read-a-compact-calculation) → 33.3.1 Read Symbols and Expand Compact Expressions

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.3 · Read a compact calculation](README.md#read-a-compact-calculation) → 33.3.1 · Read Symbols and Expand Compact Expressions. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.3 · Notation and Mathematical Language](README.md#read-a-compact-calculation) introduces how to expand a compact sum into the individual outcomes it counts.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read symbols and expand compact expressions](#lesson-33-3-1-part-1) · [2. Work it out · Compute a mean by identifying the numerator and denominator separately](#lesson-33-3-1-part-2) · [3. From the saved model to the browser](#lesson-33-3-1-part-3) · [Practice and answers](#lesson-33-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 9 of 13 in this chapter**
> 📍 Course step 512 of 579 · Current lesson 33.3.1
>
> **[Next → 33.4 Use angles and complex coordinates](../04-trigonometry-complex/README.md#use-angles-and-complex-coordinates)**
>
> [← Previous · 33.3 Read a compact calculation](README.md#read-a-compact-calculation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-3-1)

<!-- learning-navigation: end 33.3.1 top -->

</details>

<a id="lesson-33-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 33.3.1 / Steps 1–3 · Read symbols and expand compact expressions</strong></p>

<a id="lesson-33-3-1-step-1"></a>

## 1. Introduction: build intuition

You see a large Greek letter next to a list of outcomes. Imagine it as an instruction to walk from the first card to the last and add each value once. You’ll read the bounds and the denominator before calculating.

<a id="lesson-33-3-1-step-2"></a>

## 2. What it is and why it matters

Σ, called sigma, means sum. In (Σ yᵢ)/n, yᵢ is the outcome on call i, and n is the number of included calls. The sum runs from i = 1 to n. Division by n gives the arithmetic mean. With binary outcomes it equals the positive share.

<a id="lesson-33-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use a mean for a per-event summary. Use a sum for a total. A weighted mean would answer a different question if some calls had more influence. State how missing outcomes are handled before fixing n.

<a id="lesson-33-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 33.3.1 / Steps 4–5 · Work it out · Compute a mean by identifying the numerator and denominator separately</strong></p>

<a id="lesson-33-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first call has an unknown feature but a known outcome. It still belongs in this four-outcome mean. Dropping rows just because a feature is missing would change the index set. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For illustrative outcomes 1, 0 and 1, add to get two positives. Use this case to compute a mean by identifying the numerator and denominator separately.

**Worked reasoning.** Divide by the three observed opportunities to get a positive share of two thirds.

Set n to 4, expand the numerator as 1 + 0 + 0 + 1 and divide 2 by 4, giving 0.5. The program uses `sum(labels) / len(labels)` so that the denominator follows the actual included list.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("33.3.1 observed mean:", sum(labels) / len(labels))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

Can a short formula describe a whole list of values? Start after [compact calculations](README.md). Three boxes contain 2, 3 and 4 parcels. Put them in a sequence, an ordered list, and label their positions one, two and three. We write these values as `x₁ = 2`, `x₂ = 3`, `x₃ = 4`. A small lower number is a **subscript**. Read x₂ as “x sub two,” the value in position two. The position is an **index**.

![x sub one is two, x sub two is three, x sub three is four. Their sum is nine and their product is twenty-four.](../../assets/figures/33-math-bridge/03-notation-and-language/expand.png)

Look at the top row first. The large Greek letter Σ, called sigma, means add. “Sum xᵢ from i equals one to three” expands to `x₁ + x₂ + x₃`, then `2 + 3 + 4 = 9`. The lower bound says where to begin, the upper bound where to stop and i changes through those positions. A **series** is a sum of the terms of a sequence. The Greek letter Π, called capital pi, means multiply. The corresponding product expands to `2 × 3 × 4 = 24`. The sum counts all parcels. The product could count choices when there are two choices of box, three choices of wrapping and four choices of label. A product does not measure total parcels in these boxes.

A small raised number is a **superscript**. `3²` reads “three squared” and means `3 × 3 = 9`. Python writes it as `3 ** 2`. The square root `√9` asks for the nonnegative number whose square is nine, giving 3. Real square roots require input at least zero. A negative input needs another number system, covered later.

A logarithm reverses a power. Since `10² = 100`, `log₁₀(100) = 2`, read “log base ten of one hundred equals two.” It asks which power of ten gives 100. A real log needs a positive input, and its base must be positive and different from one. The natural logarithm uses a base named e, approximately 2.718. We will use it when the application needs it. In Python math.log uses that natural base and math.log10 uses base ten. The [graph lesson](../02-algebra-functions-and-graphs/01-read-a-graph.md) shows why multiplicative changes get equal spacing on a log axis.

A **set** records distinct members. Let A be {2, 4} and B be {3, 4}. The statement `2 ∈ A` means “two belongs to A.” Their intersection `A ∩ B` contains values in both, so it is {4}. A list preserves position and can repeat a value. A set has no positional order and collapses repeated members.

A logical statement can be true or false. “The count is positive and at most four” requires both conditions to hold. “The count is zero or two” accepts either condition. “If the count is negative, review the source” is an implication. It gives an action when its condition holds. It does not claim that every reviewed row has a negative count.

Use this small reference when reading later formulas.

| Mark | Say it aloud | Expanded example |
|---|---|---|
| xᵢ | x sub i | position i in the named sequence |
| x² | x squared | x times x |
| f(2) | f of two | the function's output for input two |
| Σ | sum | add the indicated terms |
| Π | product | multiply the indicated terms |
| ∈ | belongs to | two belongs to {2,4} |
| ∩ | intersection | {2,4} intersect {3,4} is {4} |

In mathematics the sequence above starts at position one. Python list indices start at zero. Thus `values[0]` accesses the mathematical x₁. Brackets select one stored value. The last list position here is values[2].

From the course folder, save the visible block as 33-math-bridge/03-notation-and-language/expand.py, or use the supplied [script](expand.py). Run `python 33-math-bridge/03-notation-and-language/expand.py`. It uses only Python's standard library.

```python
import math
values = [2, 3, 4]
print(values[0])
print(2 + 3 + 4)
print(sum(values))
print(2 * 3 * 4)
print(math.prod(values))
print(3 ** 2)
print(math.sqrt(9))
print(math.log10(100))
print(2 in {2, 4})
print(sorted({2, 4} & {3, 4}))
```

Expected output

```text
2
9
9
24
24
9
3.0
2.0
True
[4]
```

Import makes Python's supplied math tools available. The list stores the values in order. sum adds them and math.prod multiplies them. The explicit expansions provide a check before relying on the compact calls. math.sqrt computes the nonnegative square root. A dot selects a tool inside math. Curly braces define a set, in checks membership and & computes intersection. sorted creates an increasing list for predictable output. The boolean output True confirms membership. Try replacing values[0] by values[3]. IndexError means that position is beyond this three-element list. Recover by using positions 0–2. Trying math.log10(0) raises ValueError because zero lies outside this log's domain.

**Exponents.** An exponent counts repeated multiplication for a positive whole-number power. Two to the third power is 2 × 2 × 2 = 8. In Python write `2**3`. The caret is a different operator.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>values</code> | <code>[2, 3, 4]</code> |
| Terminal · final line | <code>[4]</code> |

</details>

<a id="lesson-33-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 33.3.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

The Brier score uses another mean. Replace each yᵢ in the summand with the squared difference between that call’s predicted probability and its observed outcome. Use held-out calls to evaluate the frozen model. The same averaging operation now estimates prediction error. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The backend sends a single probability for a request. To compute a mean error you also need the eventual outcomes and a defined group of calls. The browser correctly displays an estimate without claiming to measure that error. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Σ, called sigma, means sum.

**Check your understanding.** Which number changes if you sum over the first three calls rather than four?

**Try it.** Calculate the mean on those three calls and explain the numerator and denominator separately.

[Check the shared-project answers](../shared-project-answers.md#answer-33-3-1)

<a id="quiz-33-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use the new sequence 1, 3, 5. Write x₁, x₂ and x₃. Expand its sum and product by hand, then change the list and both explicit calculations in the script. Report the first Python list position, sum and product. For A = {1,5}, B = {3,5}, give the intersection. Check 5², √25 and log₁₀(1000). Explain why log₁₀(0) needs an input correction. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change the explicit additions and multiplications along with the list. Ask which power of ten gives one thousand.
</details>

[Worked answer](solutions/33-3-1.md) · [Fresh retry](practice/33-3-1.md)

**Ready to continue?** Check the essential results in the worked answer and explain what the values measure. If you needed help, revisit the hand example above, then attempt the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md)

[Research record](../../docs/math-language-sources.md)

**You’re ready to continue when you can compute a mean by identifying the numerator and denominator separately** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.4 · Trigonometry and Complex Numbers](../04-trigonometry-complex/README.md#use-angles-and-complex-coordinates). There you will represent a repeating weekly position with a pair of circle coordinates.

<!-- learning-navigation: start 33.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 9 of 13 in this chapter**
> 📍 Course step 512 of 579 · Current lesson 33.3.1
>
> **[Next → 33.4 Use angles and complex coordinates](../04-trigonometry-complex/README.md#use-angles-and-complex-coordinates)**
>
> [← Previous · 33.3 Read a compact calculation](README.md#read-a-compact-calculation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-3-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/03-notation-and-language/expand.png)

<!-- learning-navigation: end 33.3.1 bottom -->
