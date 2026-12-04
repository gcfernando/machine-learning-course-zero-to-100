<!-- node-id: 14.3.3; role: section -->
# Constrain a tree before comparing errors
<!-- learning-navigation: start 14.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 14 of 20 in this chapter**
> 📍 Course step 269 of 579 · Current lesson 14.3.3
>
> **[Next → 14.4 Count the comparisons in a search budget](../04-hyperparameter-optimization/README.md#count-the-comparisons-in-a-search-budget)**
>
> [← Previous · 14.3.2 Save a checkpoint using development performance](02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-3-3)

<!-- learning-navigation: end 14.3.3 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Tree depth, minimum leaf counts and pruning constrain its partitions. Boosting learning rate controls the contribution of each added learner; row and column sampling add other constraints. Averaging learners can reduce variance when their errors are not perfectly correlated. A large ensemble is still evaluated on the intended population and deployment budget.

![Constrain a tree before comparing errors. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/03-regularization-techniques/examples/14.3.3.py`. The [complete script](examples/14.3.3.py) also writes the displayed plot. Its calculation is

```python
predictions=[8.,10.,12.]
average=sum(predictions)/len(predictions)
values=predictions+[average]
labels=['Learner A','Learner B','Learner C','Mean prediction']
print([round(float(v),6) for v in values])
```

Expected output

```text
[8.0, 10.0, 12.0, 10.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-3-3"></a>

## Practical quiz

> [!TIP]
> Three regressors predict [6,9,12]. Compute their average and explain whether averaging always improves absolute error. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.3.3.md) · [Fresh retry](practice/14.3.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 14 of 20 in this chapter**
> 📍 Course step 269 of 579 · Current lesson 14.3.3
>
> **[Next → 14.4 Count the comparisons in a search budget](../04-hyperparameter-optimization/README.md#count-the-comparisons-in-a-search-budget)**
>
> [← Previous · 14.3.2 Save a checkpoint using development performance](02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-3-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.3.png)

<!-- learning-navigation: end 14.3.3 bottom -->
