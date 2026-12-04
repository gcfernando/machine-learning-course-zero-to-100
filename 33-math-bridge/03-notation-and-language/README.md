<!-- node-id: 33.3; role: topic -->
# Read a compact calculation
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

<a id="quiz-33-3"></a>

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
