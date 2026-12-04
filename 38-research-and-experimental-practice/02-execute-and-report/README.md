<!-- node-id: 38.2; role: topic -->
# Execute and Report
<!-- learning-navigation: start 38.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 4 of 9 in this chapter**
> 📍 Course step 552 of 579 · Current lesson 38.2
>
> **[Next → 38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)**
>
> [← Previous · 38.1.1 Turn a Claim Into a Replication Protocol](../01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-2)

<!-- learning-navigation: end 38.2 top -->

**Is the improvement paired across seeds?** Two methods run on identical splits and seeds. Subtract the baseline score for each matched run before aggregating. Show all differences so readers can see variation and sign reversals. In a repeated split design the runs may still be dependent.

![new_scores = [0.72, 0.68, 0.74] gives [0.02, -0.02, 0.04].](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2.png)

Follow the input into the calculation. A claim of universal improvement is contradicted by a negative difference on even one run.

From the course folder run `python 38-research-and-experimental-practice/02-execute-and-report/examples/38-2.py`. [Open the script](examples/38-2.py).

```python
new_scores = [0.72, 0.68, 0.74]
print([round(a-b,2) for a,b in zip(new_scores,[.7,.7,.7])])
```

Expected output

```text
[0.02, -0.02, 0.04]
```

**Reproducing experiments.** Capture the dataset snapshot, environment and command. A repeatable baseline provides a starting point for an extension with one changed factor. Keep the two results separately labeled.

**Statistical significance.** A small p-value refers to data at least as extreme under a particular null model and test. Compare the observed effect and uncertainty with a practical threshold as well. A tiny improvement can have little operational value.

<a id="quiz-38-2"></a>

## Practical quiz

> [!TIP]
> Change `new_scores` to `[0.7, 0.7, 0.7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-2.md) · [Fresh retry](practice/38-2.md). Move on when you can justify your output on a new case.

- [38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 38.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 4 of 9 in this chapter**
> 📍 Course step 552 of 579 · Current lesson 38.2
>
> **[Next → 38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)**
>
> [← Previous · 38.1.1 Turn a Claim Into a Replication Protocol](../01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-2)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2.png)

<!-- learning-navigation: end 38.2 bottom -->
