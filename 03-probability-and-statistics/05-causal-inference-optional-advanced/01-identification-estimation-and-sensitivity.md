<!-- node-id: 3.5.1; role: section -->
# Check identification before fitting
<!-- learning-navigation: start 3.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 18 of 18 in this chapter**
> 📍 Course step 64 of 579 · Current lesson 3.5.1
>
> **[Next → 4 Machine learning fundamentals](../../04-machine-learning-fundamentals/README.md#machine-learning-fundamentals)**
>
> [← Previous · 3.5 Compare like with like](README.md#compare-like-with-like)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-5-1)

<!-- learning-navigation: end 3.5.1 top -->

Suppose all four daytime shifts receive training and none of four night shifts do. Shift affects the outcome as well as treatment assignment. Conditioning on shift leaves no within-shift comparison. Even an extremely flexible fitted model must extrapolate to say what an untrained daytime shift would have done. Draw arrows from shift to training and from shift to outcome. A plausible additional arrow goes from training to outcome; the observed records alone cannot identify its effect.

![Training assignment within each shift. Day: 1 1 1 1; Night: 0 0 0 0. Neither shift contains both treatment states.](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5-1.png)

From the course folder, run `python 03-probability-and-statistics/05-causal-inference-optional-advanced/examples/3-5-1.py`. [Open the script](examples/3-5-1.py).

```python
groups = {'day':[1,1,1,1], 'night':[0,0,0,0]}
for shift,assignments in groups.items():
    print(shift, len(set(assignments))==2)
```

Expected output

```text
day False
night False
```

<a id="quiz-3-5-1"></a>

## Practical quiz

> [!TIP]
> Add one trained night shift only. Which comparison becomes possible? Which still lacks overlap? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Neither shift contains both treatment states. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-5-1.md) · [Fresh retry](practice/3-5-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 18 of 18 in this chapter**
> 📍 Course step 64 of 579 · Current lesson 3.5.1
>
> **[Next → 4 Machine learning fundamentals](../../04-machine-learning-fundamentals/README.md#machine-learning-fundamentals)**
>
> [← Previous · 3.5 Compare like with like](README.md#compare-like-with-like)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-5-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5-1.png)

<!-- learning-navigation: end 3.5.1 bottom -->
