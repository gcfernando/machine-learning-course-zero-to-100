<!-- node-id: 27.3; role: topic -->
# Serving Models via APIs
<!-- learning-navigation: start 27.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 5 of 10 in this chapter**
> 📍 Course step 438 of 579 · Current lesson 27.3
>
> **[Next → 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)**
>
> [← Previous · 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-3)

<!-- learning-navigation: end 27.3 top -->

**Does an incoming request meet the schema?** The example service expects a nonnegative whole count. A JSON string that looks numeric does not satisfy the declared type. Reject malformed requests before preprocessing. A production response includes a model version and a recoverable error message.

![quantity = 3 gives True.](../../assets/figures/27-model-deployment-and-serving/03-serving-models-via-apis/figures/27-3.png)

Follow the input into the calculation. A local HTTP client in the capstone tests both successful and rejected requests through the actual endpoint.

From the course folder run `python 27-model-deployment-and-serving/03-serving-models-via-apis/examples/27-3.py`. [Open the script](examples/27-3.py).

```python
quantity = 3
print(type(quantity) is int and quantity>=0)
```

Expected output

```text
True
```

**Authorization.** A request can have valid fields yet come from a caller who cannot use that model. Check the caller's permitted action separately from schema validation and authentication.

<a id="quiz-27-3"></a>

## Practical quiz

> [!TIP]
> Change `quantity` to `'3'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-3.md) · [Fresh retry](practice/27-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

[Run the real local HTTP and gRPC services and compare permissions and failure responses](../transport-contract.md).
<!-- learning-navigation: start 27.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 5 of 10 in this chapter**
> 📍 Course step 438 of 579 · Current lesson 27.3
>
> **[Next → 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)**
>
> [← Previous · 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-3)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/03-serving-models-via-apis/figures/27-3.png)

<!-- learning-navigation: end 27.3 bottom -->
