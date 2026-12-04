<!-- node-id: 26.5.1; role: section -->
# Promote, Recover and Reproduce a Model Release
<!-- learning-navigation: start 26.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 9 of 11 in this chapter**
> 📍 Course step 431 of 579 · Current lesson 26.5.1
>
> **[Next → 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)**
>
> [← Previous · 26.5 CI/CD for Machine Learning](README.md#cicd-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-5-1)

<!-- learning-navigation: end 26.5.1 top -->

**Which model version serves after a rejected upgrade?** Keep the approved artifact active until the candidate passes validation. A failed load should leave the serving pointer and known-good responses intact. Exercise a fresh request after rejection. A verified rollback identifies the exact artifact and confirms output parity.

![approved = False gives model-1.](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5-1.png)

Follow the input into the calculation. The pre-call HTTP check exercises an actual digest mismatch and an incompatible candidate, then reloads the approved bytes.

From the course folder run `python 26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/examples/26-5-1.py`. [Open the script](examples/26-5-1.py).

```python
approved = False
active='model-1'
if approved:
    active='model-2'
print(active)
```

Expected output

```text
model-1
```

<a id="quiz-26-5-1"></a>

## Practical quiz

> [!TIP]
> Change `approved` to `True`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-5-1.md) · [Fresh retry](practice/26-5-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 26.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 9 of 11 in this chapter**
> 📍 Course step 431 of 579 · Current lesson 26.5.1
>
> **[Next → 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)**
>
> [← Previous · 26.5 CI/CD for Machine Learning](README.md#cicd-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-5-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5-1.png)

<!-- learning-navigation: end 26.5.1 bottom -->
