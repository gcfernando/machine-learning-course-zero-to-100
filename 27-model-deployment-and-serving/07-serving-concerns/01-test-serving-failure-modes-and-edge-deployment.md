<!-- node-id: 27.7.1; role: section -->
# Test Serving Failure Modes and Edge Deployment
<!-- learning-navigation: start 27.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 10 of 10 in this chapter**
> 📍 Course step 443 of 579 · Current lesson 27.7.1
>
> **[Next → 28 Monitoring and maintenance](../../28-monitoring-and-maintenance/README.md#monitoring-and-maintenance)**
>
> [← Previous · 27.7 Serving Concerns](README.md#serving-concerns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-7-1)

<!-- learning-navigation: end 27.7.1 top -->

**Can an edge device load this model?** A device reserves 16 MiB for the runtime out of 64 MiB total. The model and its buffers must fit in the remaining 48. A successful desktop prediction cannot establish edge feasibility. Test cold load, malformed inputs and numerical parity on the target device.

![model_mib = 48 gives True.](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7-1.png)

Follow the input into the calculation. This fixture tests a memory contract. It does not claim measurement on edge hardware.

From the course folder run `python 27-model-deployment-and-serving/07-serving-concerns/examples/27-7-1.py`. [Open the script](examples/27-7-1.py).

```python
model_mib = 48
print(model_mib+16<=64)
```

Expected output

```text
True
```

**TinyML.** On a device with 64 KiB of available RAM, 40 KiB of weights and 30 KiB of working buffers do not fit together. Measure peak usage, including activations and runtime buffers, on a representative device.

<a id="quiz-27-7-1"></a>

## Practical quiz

> [!TIP]
> Change `model_mib` to `49`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-7-1.md) · [Fresh retry](practice/27-7-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 27.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 10 of 10 in this chapter**
> 📍 Course step 443 of 579 · Current lesson 27.7.1
>
> **[Next → 28 Monitoring and maintenance](../../28-monitoring-and-maintenance/README.md#monitoring-and-maintenance)**
>
> [← Previous · 27.7 Serving Concerns](README.md#serving-concerns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-7-1)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7-1.png)

<!-- learning-navigation: end 27.7.1 bottom -->
