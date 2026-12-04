<!-- node-id: 28; role: chapter -->
# Monitoring and maintenance
<!-- learning-navigation: start 28 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 1 of 12 in this chapter**
> 📍 Course step 444 of 579 · Current chapter overview 28
>
> **[Next → 28.1 Monitor data,decisions,outcomes and service together](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together)**
>
> [← Previous · 27.7.1 Test Serving Failure Modes and Edge Deployment](../27-model-deployment-and-serving/07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 28 top -->

> [!NOTE]
> Which evidence would justify changing a live model? Begin after [system design](../25-machine-learning-system-design/README.md),[split contracts](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [recourse/privacy](../17-responsible-ai-fairness-privacy-and-security/README.md). Default examples are local CPU calculations and mock records.

1. [Monitoring signals and late-label matching](01-monitoring-signals/README.md)
2. [Drift comparisons](02-drift-methods/README.md)
3. [Alerts and delayed-label triage](03-alert-response/README.md)
4. [Maintenance and promotion](04-maintenance/README.md)
5. [Visualization](05-visualization/README.md)
6. [Tool choices](06-tools/README.md)

Eleven instructional units include explanations,diagrams,code,practical tasks,keys and retries. Study estimate is four to six hours. At the checkpoint,reconcile six frozen predictions with four labels andtwo pending cases,replay a label safely,investigate a drift alert andjustify an approved recovery. Reattempt with the fresh cases tomorrow.

Run `python projects/pre-call/monitor.py` from the course root using the pinned review environment. It uses the approved artifact digest andthe same local HTTP prediction logic as the pre-call service. The [observed report](evidence/pre-call-monitor.json) contains99requests,96unique predictions andthree reporting snapshots. Dayzero has5predictions andno labels;day16has35of96labels;day26has96of96. The [operations lab](../projects/operations/README.md) separately demonstrates interrupted batch replay,tracked rejects andthe required six-prediction/four-label fixture.

[Sources](sources.md) · [Review](review.md) · [Home](../README.md)
<!-- learning-navigation: start 28 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 1 of 12 in this chapter**
> 📍 Course step 444 of 579 · Current chapter overview 28
>
> **[Next → 28.1 Monitor data,decisions,outcomes and service together](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together)**
>
> [← Previous · 27.7.1 Test Serving Failure Modes and Edge Deployment](../27-model-deployment-and-serving/07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 28 bottom -->
