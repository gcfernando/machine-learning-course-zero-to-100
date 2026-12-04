<!-- node-id: 33.1; role: topic -->
# Count the parcels
<!-- learning-navigation: start 33.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 2 of 13 in this chapter**
> 📍 Course step 505 of 579 · Current lesson 33.1
>
> **[Next → 33.1.st01 Read a change on a number line](#read-a-change-on-a-number-line)**
>
> [← Previous · 33 A bridge into mathematics](../README.md#a-bridge-into-mathematics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1)

<!-- learning-navigation: end 33.1 top -->

How many parcels will the driver collect? You only need to be able to point at one object at a time. Point to these marks and say a number for each one. Tray A has ● ●. Say “one, two.” Tray B has ● ● ●. Say “one, two, three.” The last number you say tells you how many parcels are on that tray. An empty tray holds zero parcels.

Start at two and count on once for each parcel on tray B. Three, four, five. We write this as `2 + 3 = 5`, read “two plus three equals five.” A number line puts these counts in order: **0 → 1 → 2 → 3 → 4 → 5**. Each arrow moves one parcel farther from zero.

![Tray A has two parcels and tray B has three.](../../assets/figures/33-math-bridge/01-arithmetic/tray.png)

Look at the left ends of the bars first. Both start at zero. The longer bar ends one parcel farther along.

From the course folder run `python 33-math-bridge/01-arithmetic/count.py`. The [completed script](count.py) contains these lines.

```python
tray_a = 2
tray_b = 3
print(tray_a)
print(tray_a + tray_b)
```

Your screen should show

```text
2
5
```

Each of the first two lines gives a number a name. The underscore joins words in a name. In Python the equals sign stores a value. The word `print` displays what is inside the round brackets. The plus sign adds the two counts. If Python reports an unknown name, compare its spelling with the first two lines. Try replacing 2 by 1. The total becomes 4.

<a id="quiz-33-1"></a>

## Practical quiz

> [!TIP]
> A driver finds four parcels on one tray and two on the next. Change both counts. Show the total and say what the first printed number measures. Try it before opening the hint or answer.

<details><summary><strong>Optional hint</strong></summary>

Start at four and count two steps.

</details>

<details><summary><strong>Worked answer</strong></summary>

The first line of output is 4 parcels on the first tray. The next is 6 parcels in all. A total of 2 counts only the last tray.

</details>

<a id="retry"></a>

**Check your readiness.** Explain your result aloud and include its unit. If you got stuck, revisit the worked example above and try this case. Count an empty tray and a tray holding five parcels.

<details><summary><strong>Retry answer</strong></summary>

The first line is 0. The total is 5 parcels because everything is on the second tray.

</details>

<!-- learning-navigation: start 33.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 2 of 13 in this chapter**
> 📍 Course step 505 of 579 · Current lesson 33.1
>
> **[Next → 33.1.st01 Read a change on a number line](#read-a-change-on-a-number-line)**
>
> [← Previous · 33 A bridge into mathematics](../README.md#a-bridge-into-mathematics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/tray.png)

<!-- learning-navigation: end 33.1 bottom -->
<!-- node-id: 33.1.st01; role: subtopic -->
## Read a change on a number line
<!-- learning-navigation: start 33.1.st01 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 3 of 13 in this chapter**
> 📍 Course step 506 of 579 · Current lesson 33.1.st01
>
> **[Next → 33.1.1 Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units)**
>
> [← Previous · 33.1 Count the parcels](#count-the-parcels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-st01)

<!-- learning-navigation: end 33.1.st01 top -->

Did the shelf gain or lose parcels? Read the middle mark first. Zero means no change. Marks to its left describe a loss. If five parcels were present before a pickup and three are present afterward, count two steps down. The change is minus two parcels. The shelf still holds three.

![Inventory change in parcels. −2         −1          0          +1          +2. Lost two         No change          Gained two](../../assets/figures/33-math-bridge/01-arithmetic/change.png)

From the course folder run `python 33-math-bridge/01-arithmetic/change.py`. The [script](change.py) contains

```python
before = 5
after = 3
print(after - before)
```

It prints

```text
-2
```

The minus sign between names asks for subtraction. The minus sign in the output tells you the count went down. Swapping the two names would report the change in the opposite direction. Try changing after to 6. The output becomes 1.

<a id="quiz-33-1-st01"></a>

### Practical quiz

> [!TIP]
> A shelf goes from two parcels to seven. Change the script and report both the new count and the change. Try it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Subtract the earlier count from the later count.

</details>

<details><summary><strong>Worked answer</strong></summary>

There are seven parcels and a gain of five. The script prints 5.

</details>

**Check your readiness.** Explain your result with its unit. If you got stuck, revisit the picture, then try this case. A shelf goes from six to four.

<details><summary><strong>Retry answer</strong></summary>

Four remain. The change is −2 parcels.

</details>

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 33.1.st01 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 3 of 13 in this chapter**
> 📍 Course step 506 of 579 · Current lesson 33.1.st01
>
> **[Next → 33.1.1 Compare numbers with meaningful units](01-compare-units.md#compare-numbers-with-meaningful-units)**
>
> [← Previous · 33.1 Count the parcels](#count-the-parcels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-st01)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/change.png)

<!-- learning-navigation: end 33.1.st01 bottom -->
