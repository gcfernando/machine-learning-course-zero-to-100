<!-- node-id: 27.2; role: topic -->
# Model Packaging and Serialization
<!-- learning-navigation: start 27.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 4 of 10 in this chapter**
> 📍 Course step 437 of 579 · Current lesson 27.2
>
> **[Next → 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)**
>
> [← Previous · 27.1.1 Reconcile a Batch Run and a Safe Retry](../01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-2)

<!-- learning-navigation: end 27.2 top -->

**Which bytes were approved?** Deployment stores a versioned numeric artifact and a digest obtained through a trusted channel. Recompute the digest before loading. A changed byte invalidates the approval. Python pickle formats can execute code when loaded, so source trust is essential.

![payload = 'weights-v1' gives True.](../../assets/figures/27-model-deployment-and-serving/02-model-packaging-and-serialization/figures/27-2.png)

Follow the input into the calculation. A digest does not authenticate itself if a replacement file can change its expected digest too.

From the course folder run `python 27-model-deployment-and-serving/02-model-packaging-and-serialization/examples/27-2.py`. [Open the script](examples/27-2.py).

```python
payload = 'weights-v1'
import hashlib
def digest(s):
    return hashlib.sha256(s.encode()).digest()
print(digest(payload)==digest('weights-v1'))
```

Expected output

```text
True
```

<a id="quiz-27-2"></a>

## Practical quiz

> [!TIP]
> Change `payload` to `'weights-v2'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-2.md) · [Fresh retry](practice/27-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 4 of 10 in this chapter**
> 📍 Course step 437 of 579 · Current lesson 27.2
>
> **[Next → 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)**
>
> [← Previous · 27.1.1 Reconcile a Batch Run and a Safe Retry](../01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-2)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/02-model-packaging-and-serialization/figures/27-2.png)

<!-- learning-navigation: end 27.2 bottom -->
