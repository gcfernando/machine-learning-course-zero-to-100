<!-- node-id: 23.6; role: topic -->
# Other Generative Model Families
<!-- learning-navigation: start 23.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 16 of 19 in this chapter**
> 📍 Course step 399 of 579 · Current lesson 23.6
>
> **[Next → 23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models)**
>
> [← Previous · 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-6)

<!-- learning-navigation: end 23.6 top -->

**What does a denoiser predict?** A scalar signal has been perturbed by additive noise. A simple denoiser subtracts its predicted noise from the observed value. Training diffusion models generalizes this operation over noise levels; sampling uses a schedule of reverse steps. VAEs use latent variables, and GANs learn through a discriminator.

![noisy_and_estimate = [6, 2] gives 4.](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6.png)

Follow the input into the calculation. This one-step calculation illustrates the prediction target. It does not simulate a full diffusion model.

From the course folder run `python 23-generative-ai-and-foundation-models/06-other-generative-model-families/examples/23-6.py`. [Open the script](examples/23-6.py).

```python
noisy_and_estimate = [6, 2]
noisy,noise=noisy_and_estimate
print(noisy-noise)
```

Expected output

```text
4
```

<a id="quiz-23-6"></a>

## Practical quiz

> [!TIP]
> Change `noisy_and_estimate` to `[6, -1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-6.md) · [Fresh retry](practice/23-6.md). Move on when you can justify your output on a new case.

- [23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md)

[Chapter](../README.md) · [Home](../../README.md)

> [!TIP]
> [Compute an invertible flow density, compare score/velocity targets and check a GAN gradient](../../docs/advanced-depth-workshop.md#normalizing-flow).
<!-- learning-navigation: start 23.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 16 of 19 in this chapter**
> 📍 Course step 399 of 579 · Current lesson 23.6
>
> **[Next → 23.6.1 Introduce Energy-Based Models](01-introduce-energy-based-models.md#introduce-energy-based-models)**
>
> [← Previous · 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-6)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6.png)

<!-- learning-navigation: end 23.6 bottom -->
