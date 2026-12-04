<!-- node-id: 23.2.3; role: section -->
# Inference and Decoding
<!-- learning-navigation: start 23.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 6 of 19 in this chapter**
> 📍 Course step 389 of 579 · Current lesson 23.2.3
>
> **[Next → 23.3 Adapting Foundation Models](../03-adapting-foundation-models/README.md#adapting-foundation-models)**
>
> [← Previous · 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-3)

<!-- learning-navigation: end 23.2.3 top -->

**How does temperature change sampling?** Two candidate token logits are 0 and log(3). At temperature one their exponentials have ratio 1:3. Dividing logits by a larger temperature flattens the distribution. Apply top-k or nucleus filtering before drawing according to a declared decoding policy.

![temperature = 1 gives 0.75.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-3.png)

Follow the input into the calculation. Higher temperature shifts the more likely token closer to one half in this two-token example.

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-3.py`. [Open the script](examples/23-2-3.py).

```python
temperature = 1
from math import exp,log
w=exp(log(3)/temperature)
print(round(w/(1+w),3))
```

Expected output

```text
0.75
```

<a id="quiz-23-2-3"></a>

## Practical quiz

> [!TIP]
> Change `temperature` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-3.md) · [Fresh retry](practice/23-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 6 of 19 in this chapter**
> 📍 Course step 389 of 579 · Current lesson 23.2.3
>
> **[Next → 23.3 Adapting Foundation Models](../03-adapting-foundation-models/README.md#adapting-foundation-models)**
>
> [← Previous · 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-3)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-3.png)

<!-- learning-navigation: end 23.2.3 bottom -->
