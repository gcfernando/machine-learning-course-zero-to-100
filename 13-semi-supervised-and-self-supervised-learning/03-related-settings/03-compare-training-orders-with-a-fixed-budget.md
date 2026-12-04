<!-- node-id: 13.3.3; role: section -->
# Compare training orders with a fixed budget
<!-- learning-navigation: start 13.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 14 of 14 in this chapter**
> 📍 Course step 255 of 579 · Current lesson 13.3.3
>
> **[Next → 14 Model training and optimization](../../14-model-training-and-optimization/README.md#model-training-and-optimization)**
>
> [← Previous · 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-3)

<!-- learning-navigation: end 13.3.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can ordering examples change a finite-budget result? Define easy examples by distance to the initial prediction before training. Fit the same one-parameter regressor with stochastic steps in two orders, using the same two training observations, learning rate and number of updates. Evaluate both on a separate fixed input. Different final weights after two updates reflect optimization order, not a change of allowed rows.

Curriculum learning presents easier examples first; random order is a comparison. Difficulty may depend on the task or a separate teacher, so declare it without inspecting final labels. Under enough training some differences disappear. A useful curriculum requires consistent budget-matched evidence across seeds and tasks. A favorable result in one small fixture cannot establish universal benefit.

![Same allowed training rows. Difficulty from initial residual. Two updates, same rate. Compare on untouched evaluation.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.3.py`.

```python
import random
training = [(1.,1.),(2.,2.)]
def fit(rows):
    w = 0.
    for x,y in rows:
        w -= .1 * 2*(w*x-y)*x
    return w
easy_first = sorted(training,key=lambda row: abs(row[1]))
random_order = training.copy()
random.Random(1).shuffle(random_order)
for order in [easy_first,random_order]:
    w = fit(order)
    print(order, round(w,6), round(abs(3.-w*3.),6))
```

Expected output

```text
[(1.0, 1.0), (2.0, 2.0)] 0.84 0.48
[(2.0, 2.0), (1.0, 1.0)] 0.84 0.48
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-3-3"></a>

## Practical quiz

> [!TIP]
> Reverse the declared easy-first order by hand. Compare final weight and evaluation error under the same two-update budget. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.3.md) · [Fresh retry](practice/13.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 14 of 14 in this chapter**
> 📍 Course step 255 of 579 · Current lesson 13.3.3
>
> **[Next → 14 Model training and optimization](../../14-model-training-and-optimization/README.md#model-training-and-optimization)**
>
> [← Previous · 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.3.png)

<!-- learning-navigation: end 13.3.3 bottom -->
