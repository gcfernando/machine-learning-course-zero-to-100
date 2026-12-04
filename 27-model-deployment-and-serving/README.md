<!-- node-id: 27; role: chapter -->
# Model Deployment and Serving
<!-- learning-navigation: start 27 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 1 of 10 in this chapter**
> 📍 Course step 434 of 579 · Current chapter overview 27
>
> **[Next → 27.1 Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns)**
>
> [← Previous · 26.7 Governance and Documentation](../26-mlops-and-machine-learning-engineering/07-governance-and-documentation/README.md#governance-and-documentation)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 27 top -->

> [!NOTE]
> Start with a frozen artifact, known input schema and a local test client. Follow a request through validation, prediction, monitoring and recovery. Each contract is small enough to test on a CPU.

- [27.1 Deployment Patterns](01-deployment-patterns/README.md)
- [27.1.1 Reconcile a Batch Run and a Safe Retry](01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md)
- [27.2 Model Packaging and Serialization](02-model-packaging-and-serialization/README.md)
- [27.3 Serving Models via APIs](03-serving-models-via-apis/README.md)
- [27.4 Deployment Platforms](04-deployment-platforms/README.md)
- [27.5 Model Optimization for Inference](05-model-optimization-for-inference/README.md)
- [27.6 Safe Rollout Strategies](06-safe-rollout-strategies/README.md)
- [27.7 Serving Concerns](07-serving-concerns/README.md)
- [27.7.1 Test Serving Failure Modes and Edge Deployment](07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md)

[Run real loopback requests](../projects/pre-call/serving.md) and [reconcile retries and labels](../projects/operations/README.md). Live cloud, edge hardware and distributed load tests remain optional and unverified.

## Sources and review

scikit-learn developers, [model persistence](https://scikit-learn.org/stable/model_persistence.html), read 2026-12-03. The runnable service uses the original project's numeric JSON artifact.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)
<!-- learning-navigation: start 27 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 1 of 10 in this chapter**
> 📍 Course step 434 of 579 · Current chapter overview 27
>
> **[Next → 27.1 Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns)**
>
> [← Previous · 26.7 Governance and Documentation](../26-mlops-and-machine-learning-engineering/07-governance-and-documentation/README.md#governance-and-documentation)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 27 bottom -->
