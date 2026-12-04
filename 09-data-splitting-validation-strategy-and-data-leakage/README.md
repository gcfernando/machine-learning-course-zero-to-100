<!-- node-id: 9; role: chapter -->
# Split data for the question you will answer
<!-- learning-navigation: start 9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 1 of 17 in this chapter**
> 📍 Course step 167 of 579 · Current chapter overview 9
>
> **[Next → 9.1 Give every split a declared job](01-purpose-of-splits/README.md#give-every-split-a-declared-job)**
>
> [← Previous · 8.7.1 Trace feature names, unknowns and schema at inference](../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 9 top -->

> [!NOTE]
> Will the system predict another independent order, a later event for a known customer, or a future new customer? Set the observation, prediction cutoff, feature availability, group dependence, outcome window and label arrival before inspecting data for modeling choices. Begin after [framing the timeline](../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md).

1. [Give each split its job](01-purpose-of-splits/README.md).
2. [Create a holdout](02-hold-out/README.md).
3. [Use validation that respects structure](03-cross-validation/README.md).
4. [Find and prevent leakage](04-data-leakage/README.md).
5. [Examine distribution limits](05-distribution/README.md).

Sixteen instructional units include distinct worked examples, local diagrams, practical tasks, separate solutions and retries. Study estimate is five to seven hours. CPU scripts need NumPy 2.2.3 and scikit-learn 1.6.1; the shared project uses the pinned review environment.

At the checkpoint, write a split contract for future new customers, assert group/time/label boundaries and show that an extreme evaluation row cannot change a training median. Compare the deliberately invalid leakage demonstration with the valid training-only example. Report raw and population-weighted error on the fixed group fixture. Reattempt the new-customer and median exercises tomorrow with the fresh inputs.

[Pre-call four-cohort project](../projects/pre-call/README.md) · [Sources](sources.md) · [Checks and review](review.md) · [Home](../README.md)
<!-- learning-navigation: start 9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 1 of 17 in this chapter**
> 📍 Course step 167 of 579 · Current chapter overview 9
>
> **[Next → 9.1 Give every split a declared job](01-purpose-of-splits/README.md#give-every-split-a-declared-job)**
>
> [← Previous · 8.7.1 Trace feature names, unknowns and schema at inference](../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 9 bottom -->
