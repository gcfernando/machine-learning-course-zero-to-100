<!-- node-id: 33.3.1; role: section -->
# Read symbols and expand compact expressions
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

<a id="quiz-33-3-1"></a>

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
