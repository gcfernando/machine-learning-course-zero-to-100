<!-- node-id: 33.1.1; role: section -->
# Compare numbers with meaningful units
<!-- learning-navigation: start 33.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 4 of 13 in this chapter**
> 📍 Course step 507 of 579 · Current lesson 33.1.1
>
> **[Next → 33.1.1.1 Read a share and a packing rate](#read-a-share-and-a-packing-rate)**
>
> [← Previous · 33.1.st01 Read a change on a number line](README.md#read-a-change-on-a-number-line)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-1)

<!-- learning-navigation: end 33.1.1 top -->

Which order took longer to pack? A row runs across a table and describes one order. A column runs down and describes one kind of information. Read each number together with its unit, the name of the thing counted.

| Order | Packing time |
|---|---|
| A | 120 seconds |
| B | 4 minutes |

One minute has 60 seconds. Count two groups of 60 seconds to reach 120. That makes A's time two minutes. B took two minutes longer. Sharing the total of six minutes equally between two orders gives three minutes per order. This equal share is the **mean**.

![Order A takes two minutes and B takes four minutes.](../../assets/figures/33-math-bridge/01-arithmetic/minutes.png)

Both bars start at zero minutes. The second is twice as long. Comparing 120 directly with 4 would reverse your answer.

From the course folder run `python 33-math-bridge/01-arithmetic/times.py`. The [completed script](times.py) contains these lines.

```python
seconds_a = 120
minutes_a = seconds_a / 60
minutes_b = 4
print(minutes_a)
print((minutes_a + minutes_b) / 2)
```

Your screen should show

```text
2.0
3.0
```

The slash means divide. The inner round brackets make Python add the two times before dividing by two. The dot in 3.0 marks the decimal place. Here 3.0 is exactly three. Try changing 120 to 60. The mean becomes 2.5 minutes, halfway between two and three. If a sheet labels 120 as hours but the packing timer shows seconds, ask which unit is correct before saving a converted value.

<a id="quiz-33-1-1"></a>

## Practical quiz

> [!TIP]
> Order C took 180 seconds and D took five minutes. Convert C, identify the slower order, then run the changed program and interpret both lines. Try it before opening the hint or answer.

<details><summary><strong>Optional hint</strong></summary>

How many groups of 60 make 180?

</details>

<details><summary><strong>Worked answer</strong></summary>

C took 3 minutes. D took longer at 5 minutes. The lines show 3.0 minutes for C and 4.0 minutes per order on average. Dividing 185 by two mixes units.

</details>

<a id="retry"></a>

**Check your readiness.** Explain your result aloud and include its unit. If you got stuck, revisit the worked example above and try this case. E took 60 seconds and F took three minutes. Which took longer and what was the mean?

<details><summary><strong>Retry answer</strong></summary>

The output is 1.0 then 2.0. F took longer. Four total minutes shared across two orders gives two minutes per order.

</details>

<!-- learning-navigation: start 33.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 4 of 13 in this chapter**
> 📍 Course step 507 of 579 · Current lesson 33.1.1
>
> **[Next → 33.1.1.1 Read a share and a packing rate](#read-a-share-and-a-packing-rate)**
>
> [← Previous · 33.1.st01 Read a change on a number line](README.md#read-a-change-on-a-number-line)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/minutes.png)

<!-- learning-navigation: end 33.1.1 bottom -->
<!-- node-id: 33.1.1.1; role: subsection -->
## Read a share and a packing rate
<!-- learning-navigation: start 33.1.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 5 of 13 in this chapter**
> 📍 Course step 508 of 579 · Current lesson 33.1.1.1
>
> **[Next → 33.2 Use a rule with a changing input](../02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input)**
>
> [← Previous · 33.1.1 Compare numbers with meaningful units](#compare-numbers-with-meaningful-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-1-1-1)

<!-- learning-navigation: end 33.1.1.1 top -->

How many orders in a group finished on time? Read the count beside each bar first. Three orders were on time and one was late. Out of four in all, the on-time share is three quarters, written 3/4. Make 25 copies of this group and you would have 75 on-time orders among 100 orders. The word percent means out of one hundred. The on-time share is 75 percent.

![Three orders finished on time and one was late. The two bars show counts from zero.](../../assets/figures/33-math-bridge/01-arithmetic/share.png)

From the course folder run `python 33-math-bridge/01-arithmetic/share.py`. The [script](share.py) contains

```python
on_time = 3
total = 4
share = on_time / total
print(share)
print(share * 100)
print(total / 2)
```

It prints

```text
0.75
75.0
2.0
```

The star means multiply. The first line of output is the share. The second expresses it as a percentage. Suppose the four orders took two hours in all. The final division gives a rate of two orders per hour. This rate measures work completed per unit of time. If all four had finished on time, the share would rise from 75 to 100 percent, a difference of 25 percentage points. A group with zero orders has no defined on-time share because division by zero is undefined.

<a id="quiz-33-1-1-1"></a>

### Practical quiz

> [!TIP]
> Six orders finished in three hours. Three finished on time. Report the on-time percentage and the overall rate. Change the final divisor to the actual hours. Try it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Use all orders for the percentage denominator and all hours for the rate denominator.

</details>

<details><summary><strong>Worked answer</strong></summary>

3 divided by 6 gives 0.5. Multiplying by 100 gives 50 percent. 6 orders divided by 3 hours gives 2 orders per hour. The same rate can accompany different on-time percentages.

</details>

**Check your readiness.** Explain your result with its unit. If you got stuck, revisit the picture, then try this case. Two of eight orders finished on time, and the eight took two hours.

<details><summary><strong>Retry answer</strong></summary>

25 percent finished on time. The overall rate was 4 orders per hour.

</details>

[Return to the first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/README.md) · [Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 33.1.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 5 of 13 in this chapter**
> 📍 Course step 508 of 579 · Current lesson 33.1.1.1
>
> **[Next → 33.2 Use a rule with a changing input](../02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input)**
>
> [← Previous · 33.1.1 Compare numbers with meaningful units](#compare-numbers-with-meaningful-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-1-1-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/01-arithmetic/share.png)

<!-- learning-navigation: end 33.1.1.1 bottom -->
