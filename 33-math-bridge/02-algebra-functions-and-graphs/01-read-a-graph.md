<!-- node-id: 33.2.1; role: section -->
# Read a graph and evaluate a function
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

<a id="quiz-33-2-1"></a>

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
