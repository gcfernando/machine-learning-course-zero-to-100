<!-- node-id: 27.4; role: topic -->
# Deployment Platforms
<!-- learning-navigation: start 27.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 6 of 10 in this chapter**
> 📍 Course step 439 of 579 · Current lesson 27.4
>
> **[Next → 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)**
>
> [← Previous · 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-4)

<!-- learning-navigation: end 27.4 top -->

**Which platform meets the throughput requirement?** A host serves two requests per second per worker in a small benchmark. At three workers the simplified capacity bound is six requests per second. Compare this with required load, memory and availability. Queuing and shared hardware can reduce real capacity.

![workers = 3 gives 6 requests/s.](../../assets/figures/27-model-deployment-and-serving/04-deployment-platforms/figures/27-4.png)

Follow the input into the calculation. This is an idealized planning calculation. Run a load test on the intended platform before relying on it.

From the course folder run `python 27-model-deployment-and-serving/04-deployment-platforms/examples/27-4.py`. [Open the script](examples/27-4.py).

```python
workers = 3
print(2*workers,'requests/s')
```

Expected output

```text
6 requests/s
```

<a id="quiz-27-4"></a>

## Practical quiz

> [!TIP]
> Change `workers` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-4.md) · [Fresh retry](practice/27-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 6 of 10 in this chapter**
> 📍 Course step 439 of 579 · Current lesson 27.4
>
> **[Next → 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)**
>
> [← Previous · 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-4)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/04-deployment-platforms/figures/27-4.png)

<!-- learning-navigation: end 27.4 bottom -->
