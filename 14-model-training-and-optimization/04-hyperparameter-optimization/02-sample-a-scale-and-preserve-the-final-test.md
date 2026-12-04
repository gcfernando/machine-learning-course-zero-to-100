<!-- node-id: 14.4.2; role: section -->
# Sample a scale and preserve the final test
<!-- learning-navigation: start 14.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 17 of 20 in this chapter**
> 📍 Course step 272 of 579 · Current lesson 14.4.2
>
> **[Next → 14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)**
>
> [← Previous · 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4-2)

<!-- learning-navigation: end 14.4.2 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Regularization and learning rates often span orders of magnitude. A log-uniform draw gives equal probability mass to equal log intervals. Keep scaling inside folds and search only training/development data. GridSearchCV, RandomizedSearchCV and HalvingGridSearchCV are local interfaces. Optuna, Ray Tune, Hyperopt and KerasTuner organize richer trials. MLflow and Weights & Biases record configurations and artifacts but do not validate a split automatically.

![Sample a scale and preserve the final test. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.2.py`. The [complete script](examples/14.4.2.py) also writes the displayed plot. Its calculation is

```python
import numpy as np
rng=np.random.default_rng(7)
values=np.exp(rng.uniform(np.log(.001),np.log(1),size=4)).tolist()
labels=['Trial '+str(i+1) for i in range(4)]
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.075039, 0.491633, 0.212352, 0.004738]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-4-2"></a>

## Practical quiz

> [!TIP]
> Check every sampled rate lies between 0.001 and one. Change the seed and explain which repeatability claim changes. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.2.md) · [Fresh retry](practice/14.4.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 17 of 20 in this chapter**
> 📍 Course step 272 of 579 · Current lesson 14.4.2
>
> **[Next → 14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)**
>
> [← Previous · 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.2.png)

<!-- learning-navigation: end 14.4.2 bottom -->
