<!-- node-id: 32.3; role: topic -->
# Choose an action from an item count
<!-- learning-navigation: start 32.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 6 of 10 in this chapter**
> 📍 Course step 499 of 579 · Current lesson 32.3
>
> **[Next → 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)**
>
> [← Previous · 32.2.1 Verify the interpreter and run a script](../02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-3)

<!-- learning-navigation: end 32.3 top -->

[Course home](../../README.md) · [Chapter](../README.md)

Should an order with three items receive a late-delivery warning? Begin after the counting bridge. A rule is an instruction for deciding. This demonstration uses a cutoff of three items. Two items is below three, three meets the cutoff and four exceeds it. All counts are known when the order arrives.

![Input items is 3. The declared cutoff is 3. The comparison 3 >= 3 prints True.](../../assets/figures/32-getting-started-from-zero/figures/32-3.png)

Orders A through E have one, two, three, four and five items. Start at C, the first bar that reaches three. The chart shows counts available at submission.

```python
items = 3
print(items >= 3)
```

The first line stores three under items. The comparison >= means at least. Python prints True when the comparison holds and False otherwise. Save as examples/topic-32.3.py and run python examples/topic-32.3.py. If items is reported as an unknown name, run the assignment line too and check the spelling. The following section turns this comparison into a Yes or No prediction and checks observed outcomes.

Expected output

```text
True
```

<a id="quiz-32-3"></a>

## Practical quiz 32.3

> [!TIP]
> For a new order with two items, predict the comparison output before running the changed script. Explain whether it reaches the three-item cutoff. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change one input and check the saved file before rerunning.
</details>

[Worked answer](solutions/32-3.md) · [Fresh retry](practice/32-3.md)

You are ready when your output agrees and you can explain it. Otherwise revisit the example and attempt the fresh retry before opening its answer.

[Begin the section](01-threshold-rule.md)
<!-- learning-navigation: start 32.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 6 of 10 in this chapter**
> 📍 Course step 499 of 579 · Current lesson 32.3
>
> **[Next → 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)**
>
> [← Previous · 32.2.1 Verify the interpreter and run a script](../02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-3)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-3.png)

<!-- learning-navigation: end 32.3 bottom -->
