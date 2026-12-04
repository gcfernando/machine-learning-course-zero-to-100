<!-- node-id: 26.3; role: topic -->
# Versioning and Reproducibility
<!-- learning-navigation: start 26.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 5 of 11 in this chapter**
> 📍 Course step 427 of 579 · Current lesson 26.3
>
> **[Next → 26.4 ML Pipelines and Orchestration](../04-ml-pipelines-and-orchestration/README.md#ml-pipelines-and-orchestration)**
>
> [← Previous · 26.2.1 Move a Notebook Into Tested Software](../02-software-engineering-for-ml/01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-3)

<!-- learning-navigation: end 26.3 top -->

**Can two runs silently use different training files?** Give each raw snapshot and configuration a fingerprint. When a byte changes, the digest changes even if the filename stays the same. Keep a trusted reference digest and record the software and preprocessing versions with the run.

![payload = '1,2' gives True.](../../assets/figures/26-mlops-and-machine-learning-engineering/03-versioning-and-reproducibility/figures/26-3.png)

Follow the input into the calculation. An exact digest detects byte changes. It cannot establish that the trusted source was correct or the data relevant.

From the course folder run `python 26-mlops-and-machine-learning-engineering/03-versioning-and-reproducibility/examples/26-3.py`. [Open the script](examples/26-3.py).

```python
payload = '1,2'
import hashlib
def key(x):
    return hashlib.sha256(x.encode()).hexdigest()
print(key(payload)==key('1,2'))
```

Expected output

```text
True
```

<a id="quiz-26-3"></a>

## Practical quiz

> [!TIP]
> Change `payload` to `'1,3'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-3.md) · [Fresh retry](practice/26-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 5 of 11 in this chapter**
> 📍 Course step 427 of 579 · Current lesson 26.3
>
> **[Next → 26.4 ML Pipelines and Orchestration](../04-ml-pipelines-and-orchestration/README.md#ml-pipelines-and-orchestration)**
>
> [← Previous · 26.2.1 Move a Notebook Into Tested Software](../02-software-engineering-for-ml/01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-3)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/03-versioning-and-reproducibility/figures/26-3.png)

<!-- learning-navigation: end 26.3 bottom -->
