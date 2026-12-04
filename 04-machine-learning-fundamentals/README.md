<!-- node-id: 4; role: chapter -->
# Machine learning fundamentals
<!-- learning-navigation: start 4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 1 of 12 in this chapter**
> 📍 Course step 65 of 579 · Current chapter overview 4
>
> **[Next → 4.1 Decide whether examples should choose the rule](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)**
>
> [← Previous · 3.5.1 Check identification before fitting](../03-probability-and-statistics/05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 4 top -->

> [!NOTE]
> Can a rule learned from examples help a real decision? By the end of this chapter you will name the input and target, distinguish learning settings and output contracts, compare fitting and new-case performance, and explain when a simple rule is adequate.

Start after the first prediction exercise, basic counting and Chapter 1 Python lists and loops. Review prerequisites at each topic if a symbol is new. The chapter begins with concrete decisions. Advanced bridges explain the scope of learning-theory terms before later mathematical treatment. The examples are small, original synthetic fixtures and run offline with Python's standard library.

- [4.1 — Decide whether examples should choose the rule](01-what-is-machine-learning/README.md)
- [4.2 — Match the learning setting to the available feedback](02-learning-paradigms/README.md)
- [4.3 — Choose what form the prediction must take](03-supervised-task-types/README.md)
- [4.4 — Separate choosing a model from checking it](04-core-concepts/README.md)
- [4.5 — Put the evaluation boundary into the workflow](05-lifecycle/README.md)

## Chapter checkpoint

Write a short brief for predicting packing duration. State one input known at submission, the target with its unit, the observation unit, the time the outcome becomes available and a simple baseline. Explain which data may choose a model and which must be reserved to check it. Then convert the task into a late/on-time alert under a declared review capacity. Explain why the output type and loss change.

An acceptable duration brief uses submitted item count as a feature, one order as its unit, actual packing minutes as its target and a training-only constant or simple count rule as its baseline. The outcome becomes known when packing finishes. A later delivery outcome has a different horizon. Fit and tune on permitted development partitions, freeze the whole workflow before final testing, and select an alert using probabilities, costs and capacity. If this distinction is difficult, revisit 4.3, 4.4.1, 4.4.5 and 4.5.1 and complete a fresh retry.

[Continue to problem framing](../05-problem-framing-and-data-collection/README.md) · [Course home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Author verification](evidence/review.md)
<!-- learning-navigation: start 4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 1 of 12 in this chapter**
> 📍 Course step 65 of 579 · Current chapter overview 4
>
> **[Next → 4.1 Decide whether examples should choose the rule](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)**
>
> [← Previous · 3.5.1 Check identification before fitting](../03-probability-and-statistics/05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 4 bottom -->
