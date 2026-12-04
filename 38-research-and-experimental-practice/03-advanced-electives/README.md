<!-- node-id: 38.3; role: topic -->
# Advanced Electives
<!-- learning-navigation: start 38.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 6 of 9 in this chapter**
> 📍 Course step 554 of 579 · Current lesson 38.3
>
> **[Next → 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)**
>
> [← Previous · 38.2.1 Run an Ablation and Write a Negative-Results Report](../02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3)

<!-- learning-navigation: end 38.3 top -->

**Which held-out unit matches deployment?** A study deploying to unseen sites needs a site-disjoint test. Random records from nearby locations may share local conditions. Define the separation unit before sampling. The same principle can apply to patients, devices or time blocks.

![test_sites = ['north'] gives ['north'].](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3.png)

Follow the input into the calculation. An empty intersection verifies disjoint site IDs. A spatial buffer may be necessary if site boundaries are close.

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3.py`. [Open the script](examples/38-3.py).

```python
test_sites = ['north']
train_sites={'east','north'}
print(sorted(train_sites.intersection(test_sites)))
```

Expected output

```text
['north']
```

<a id="quiz-38-3"></a>

## Practical quiz

> [!TIP]
> Change `test_sites` to `['west']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3.md) · [Fresh retry](practice/38-3.md). Move on when you can justify your output on a new case.

- [38.3.1 Geospatial ML](01-geospatial-ml.md)
- [38.3.2 Scientific ML](02-scientific-ml.md)
- [38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 38.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 6 of 9 in this chapter**
> 📍 Course step 554 of 579 · Current lesson 38.3
>
> **[Next → 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)**
>
> [← Previous · 38.2.1 Run an Ablation and Write a Negative-Results Report](../02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3.png)

<!-- learning-navigation: end 38.3 bottom -->
