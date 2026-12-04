<!-- node-id: 33.2; role: topic -->
# Use a rule with a changing input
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

<a id="quiz-33-2"></a>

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
