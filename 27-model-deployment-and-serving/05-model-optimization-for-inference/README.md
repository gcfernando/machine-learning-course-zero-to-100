<!-- node-id: 27.5; role: topic -->
# Model Optimization for Inference
<!-- learning-navigation: start 27.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 7 of 10 in this chapter**
> 📍 Course step 440 of 579 · Current lesson 27.5
>
> **[Next → 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)**
>
> [← Previous · 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-5)

<!-- learning-navigation: end 27.5 top -->

**How much parameter memory does quantization change?** A model has eight scalar weights. Float32 uses four bytes per weight; int8 uses one, plus any scale and zero-point metadata. Compute the raw weight payload before comparing model accuracy and latency on representative inputs.

![bytes_each = 4 gives 32 bytes.](../../assets/figures/27-model-deployment-and-serving/05-model-optimization-for-inference/figures/27-5.png)

Follow the input into the calculation. Raw weight size excludes activations, scales and runtime overhead. Compression alone cannot prove speedup.

From the course folder run `python 27-model-deployment-and-serving/05-model-optimization-for-inference/examples/27-5.py`. [Open the script](examples/27-5.py).

```python
bytes_each = 4
print(8*bytes_each,'bytes')
```

Expected output

```text
32 bytes
```

<a id="quiz-27-5"></a>

## Practical quiz

> [!TIP]
> Change `bytes_each` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-5.md) · [Fresh retry](practice/27-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 7 of 10 in this chapter**
> 📍 Course step 440 of 579 · Current lesson 27.5
>
> **[Next → 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)**
>
> [← Previous · 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-5)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/05-model-optimization-for-inference/figures/27-5.png)

<!-- learning-navigation: end 27.5 bottom -->
