<!-- node-id: 22.7; role: topic -->
# Declare an exploration probability
<!-- learning-navigation: start 22.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 9 of 9 in this chapter**
> 📍 Course step 383 of 579 · Current lesson 22.7
>
> **[Next → 23 Generative AI and Foundation Models](../../23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models)**
>
> [← Previous · 22.6.1 Audit an exposure-aware popularity policy](../06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-7)

<!-- learning-navigation: end 22.7 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

A contextual bandit chooses actions under a logging policy and observes selected feedback. Exploration assigns some probability to alternatives so evidence can be collected. Off-policy estimates require known propensities, overlap and the needed causal assumptions. Multi-objective ranking trades engagement against longer-term outcomes under declared weights or constraints. Provider and consumer fairness can require different exposure and utility checks.

![Declare an exploration probability. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/07-advanced-topics-optional/figures/22.7.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/07-advanced-topics-optional/examples/22.7.py`. The [complete program](examples/22.7.py) also writes the displayed figure.

```python
epsilon=.2
actions=2
values=[1-epsilon+epsilon/actions,epsilon/actions]
labels=['Greedy action probability','Other action probability']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.9, 0.1]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-7"></a>

## Practical quiz

> [!TIP]
> Use epsilon 0.4 with two actions under uniform exploration. Compute both probabilities. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.7.md) · [Fresh retry](practice/22.7.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 9 of 9 in this chapter**
> 📍 Course step 383 of 579 · Current lesson 22.7
>
> **[Next → 23 Generative AI and Foundation Models](../../23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models)**
>
> [← Previous · 22.6.1 Audit an exposure-aware popularity policy](../06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-7)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/07-advanced-topics-optional/figures/22.7.png)

<!-- learning-navigation: end 22.7 bottom -->
