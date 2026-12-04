<!-- node-id: 7.5.3; role: section -->
# Put two clock readings on one timeline
<!-- learning-navigation: start 7.5.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 28 of 33 in this chapter**
> 📍 Course step 130 of 579 · Current lesson 7.5.3
>
> **[Next → 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)**
>
> [← Previous · 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-3)

<!-- learning-navigation: end 7.5.3 top -->

A departure at 09:00 with offset +02:00 is 07:00 UTC. An arrival at 08:00 UTC is one hour later. Subtracting naive local clock fields would suggest a negative duration. Keep the original offset for audit. Local weekday or hour features also need the correct local timezone.

![09:00 +02 = 07:00 UTC; Arrival 08:00 UTC](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-3.py`. [Open the script](examples/7-5-3.py).

```python
from datetime import datetime
a = datetime.fromisoformat('2025-06-02T09:00:00+02:00')
b = datetime.fromisoformat('2025-06-02T08:00:00+00:00')
print((b-a).total_seconds()/3600)
```

Expected output

```text
1.0
```



<a id="quiz-7-5-3"></a>

## Practical quiz

> [!TIP]
> Departure is 14:00 +01 and arrival is 14:45 UTC. Compute elapsed time.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-3.md) · [Fresh retry](practice/7-5-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 28 of 33 in this chapter**
> 📍 Course step 130 of 579 · Current lesson 7.5.3
>
> **[Next → 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)**
>
> [← Previous · 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-3.png)

<!-- learning-navigation: end 7.5.3 bottom -->
