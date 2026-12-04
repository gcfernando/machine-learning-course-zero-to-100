<!-- node-id: 16; role: chapter -->
# Interpretability and explainable AI
<!-- learning-navigation: start 16 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 1 of 8 in this chapter**
> 📍 Course step 298 of 579 · Current chapter overview 16
>
> **[Next → 16.1 State what an explanation is allowed to explain](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)**
>
> [← Previous · 15.8.1 Check Which Outcomes You Can Observe](../15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 16 top -->

> [!NOTE]
> What does an explanation establish about a model's prediction? This chapter checks scope, coefficients, global perturbations, local attributions, gradient paths and stability. The examples identify the fitted or declared model, output scale and background before interpreting a number. Their arithmetic is inspectable on CPU without installing SHAP or a deep-learning runtime.

Complete probability/action costs in 4.4.5 and held-out importance in 8.5.4 first. The analytic gradient example is a bridge to fuller neural-network treatment in Chapter 18. An attribution's completeness is a calculation property; practical explanations also need faithfulness, plausibility and stability checks. Read the source record for bounded methods and unverified extensions.

- [16.1 ? State what an explanation is allowed to explain](01-foundations/README.md)
- [16.2 ? Read coefficients on the scale they were fitted](02-interpretable-models/README.md)
- [16.3 ? Ask what a global perturbation changes](03-global-methods/README.md)
- [16.4 ? Compute a local attribution and its baseline](04-local-methods/README.md)
- [16.5 ? Check a gradient attribution against its output difference](05-deep-learning/README.md)
- [16.6 ? Test the limits before communicating an explanation](06-limitations-and-practice/README.md)

## Chapter checkpoint

For one model prediction, publish the input, schema, output scale, model version, explanation method, background and attributions. Verify whether they reconstruct the modeled output difference. Change the background and inspect the effect. Compare seed variation when two features are correlated. State one non-causal interpretation and one question the explanation cannot answer.

Use the separate fresh retries in 16.4 and 16.6.1 if you cannot yet explain the baseline or additivity check. A complete report can reproduce the values and identify the assumptions that make the explanation meaningful. Follow the normal navigation when you are ready.

[Continue to responsible AI](../17-responsible-ai-fairness-privacy-and-security/README.md) · [Home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Review evidence](evidence/review.md)
<!-- learning-navigation: start 16 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 1 of 8 in this chapter**
> 📍 Course step 298 of 579 · Current chapter overview 16
>
> **[Next → 16.1 State what an explanation is allowed to explain](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)**
>
> [← Previous · 15.8.1 Check Which Outcomes You Can Observe](../15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 16 bottom -->
