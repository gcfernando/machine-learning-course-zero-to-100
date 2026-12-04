<!-- node-id: 1.1; role: topic -->
# Python for machine learning
<!-- learning-navigation: start 1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 2 of 17 in this chapter**
> 📍 Course step 10 of 579 · Current lesson 1.1
>
> **[Next → 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)**
>
> [← Previous · 1 Programming and tooling](../README.md#programming-and-tooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1)

<!-- learning-navigation: end 1.1 top -->

How many parcels are in three orders? You need to run a saved script from Chapter 32 and add whole counts from the Chapter 33 bridge. Python repeats a written calculation so that you can check each stage of a data job.

The orders hold 2, 4 and 6 items. Begin with zero items counted. Add 2 to get 2. Add 4 to get 6. Add 6 to get 12 parcels. A running total is the total after each step.

![After reading 2 items the total is 2. After 4 more it is 6. After 6 more it is 12 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/batch.png)

Start with the top bar. Its label names the first input. Read down the chart and compare the bar lengths to see the running total rise from 2 to 6 to 12 parcels across the three orders.

From the folder containing the course README run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/batch.py`. The [saved script](examples/batch.py) contains these lines.

```python
counts = [2, 4, 6]
total = 0
for count in counts:
    total = total + count
    print("running total", total)
print("parcels", total)
```

Expected output

```text
running total 2
running total 6
running total 12
parcels 12
```

Square brackets store an ordered list. A comma separates its entries. The first line associates that list with the name `counts`. `total = 0` starts the count at zero. `for` repeats the four-space-indented block for each list entry in order. The colon begins that block. `count` takes each current value. The next assignment reads the previous total, adds the current count, then stores the new total. `print` displays the label in quotation marks followed by that number. The last line has no leading indentation, so it runs once after the loop. Moving that line into the loop would print three final labels before the job had finished.

Try changing only 6 to 8. Predict totals 2, 6 and 14, then run. If Python reports an indentation error, align both repeated actions four spaces after `for`. Keep the final print aligned with `for`.

<a id="quiz-1-1"></a>

## Practical quiz

> [!TIP]
> A new batch holds 1, 3 and 5 items. Change the saved script or a personal copy. Before running, write the three running totals. Run it and explain why the last total equals the last printed parcel count. Produce all four lines. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Carry the previous total into the next addition.

</details>

[Worked answer](solutions/1.1.md) · [Fresh retry](practice/1.1.md)

**Ready?** Continue when you can predict and reproduce every running total and explain where the update repeats. Otherwise revisit the left-to-right bars and try the fresh retry before opening its answer.

[Chapter](../README.md) · [Home](../../README.md) · [Research](sources.md)


[Efficient numerical code](02-efficient-numerical-code.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 2 of 17 in this chapter**
> 📍 Course step 10 of 579 · Current lesson 1.1
>
> **[Next → 1.1.1 Use Python values, containers and reusable calculations](01-language-fundamentals.md#language-fundamentals)**
>
> [← Previous · 1 Programming and tooling](../README.md#programming-and-tooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/batch.png)

<!-- learning-navigation: end 1.1 bottom -->
