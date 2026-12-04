<!-- node-id: 24.7; role: topic -->
# Applications and Tools
<!-- learning-navigation: start 24.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 13 of 13 in this chapter**
> 📍 Course step 415 of 579 · Current lesson 24.7
>
> **[Next → 25 Machine learning system design](../../25-machine-learning-system-design/README.md#machine-learning-system-design)**
>
> [← Previous · 24.6.1 Evaluate a Policy From Logged Data](../06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-7)

<!-- learning-navigation: end 24.7 top -->

**What ends a simulator episode?** In a small warehouse simulator, reaching the delivery bay terminates the task. Reaching a time limit truncates observation. Record both flags so learning and evaluation can apply the intended bootstrap and reporting rules. Test policies on the CPU simulator before drawing application conclusions.

![ending = 'bay' gives True False.](../../assets/figures/24-reinforcement-learning/07-applications-and-tools/figures/24-7.png)

Follow the input into the calculation. The flags identify different causes of episode completion. A deployment needs its own evaluation of action constraints and recovery.

From the course folder run `python 24-reinforcement-learning/07-applications-and-tools/examples/24-7.py`. [Open the script](examples/24-7.py).

```python
ending = 'bay'
print(ending=='bay',ending=='time')
```

Expected output

```text
True False
```

<a id="quiz-24-7"></a>

## Practical quiz

> [!TIP]
> Change `ending` to `'time'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-7.md) · [Fresh retry](practice/24-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 13 of 13 in this chapter**
> 📍 Course step 415 of 579 · Current lesson 24.7
>
> **[Next → 25 Machine learning system design](../../25-machine-learning-system-design/README.md#machine-learning-system-design)**
>
> [← Previous · 24.6.1 Evaluate a Policy From Logged Data](../06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-7)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/07-applications-and-tools/figures/24-7.png)

<!-- learning-navigation: end 24.7 bottom -->
