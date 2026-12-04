<!-- node-id: 38.1; role: topic -->
# Read and Plan
<!-- learning-navigation: start 38.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 2 of 9 in this chapter**
> 📍 Course step 550 of 579 · Current lesson 38.1
>
> **[Next → 38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)**
>
> [← Previous · 38 Research and Experimental Practice](../README.md#research-and-experimental-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-1)

<!-- learning-navigation: end 38.1 top -->

**What would count as a successful replication?** Freeze the task, evaluation population, baseline, randomization and acceptance range before running a study. A replication repeats an existing claim. Adding a new population or a different model asks an extension question. Register it separately before seeing its outcome.

![observed = 0.72 gives True.](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1.png)

Follow the input into the calculation. The toy interval is a declared criterion. A result above it still lies outside the specified replication target.

From the course folder run `python 38-research-and-experimental-practice/01-read-and-plan/examples/38-1.py`. [Open the script](examples/38-1.py).

```python
observed = 0.72
print(0.70<=observed<=0.75)
```

Expected output

```text
True
```

**Literature reviews.** Write down the search question, inclusion criteria and evidence table before comparing papers. Two evaluations on different populations can disagree without either paper containing an arithmetic error.

<a id="quiz-38-1"></a>

## Practical quiz

> [!TIP]
> Change `observed` to `0.65`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-1.md) · [Fresh retry](practice/38-1.md). Move on when you can justify your output on a new case.

- [38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 38.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 2 of 9 in this chapter**
> 📍 Course step 550 of 579 · Current lesson 38.1
>
> **[Next → 38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)**
>
> [← Previous · 38 Research and Experimental Practice](../README.md#research-and-experimental-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1.png)

<!-- learning-navigation: end 38.1 bottom -->
