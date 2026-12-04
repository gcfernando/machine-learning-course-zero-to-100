<!-- node-id: 5.1.4; role: section -->
# Make constraints measurable
<!-- learning-navigation: start 5.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 6 of 16 in this chapter**
> 📍 Course step 82 of 579 · Current lesson 5.1.4
>
> **[Next → 5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)**
>
> [← Previous · 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-4)

<!-- learning-navigation: end 5.1.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Will a result arrive before the dispatcher acts? If an action is required within 100 milliseconds of submission, a daily batch cannot serve that decision. Batch prediction processes a collected set together; online prediction answers arriving requests. A batch may still suit tomorrow's planning. Specify the exact deadline, expected request rate, memory, budget, hardware and who needs an explanation.

Convert the limits into checks. At 40 requests per second with .05 seconds of service time each, a serial worker can handle at most 20 per second without batching or concurrency. Queueing and peak loads need measurement, not this arithmetic alone. A synthetic timing exercise establishes an interface contract, while real load testing must use the intended model and machine. Jurisdiction and use can impose additional rules, which require current assessment.

![Deadline 100 milliseconds. Measured 30,45,80,120. One violation: 120. Investigate load and queue.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.4.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.4.py`.

```python
deadline_ms = 100
measured_ms = [30, 45, 80, 120]
violations = [value for value in measured_ms if value > deadline_ms]
print(violations)
print("serial capacity", 1/.05)
```

Expected output

```text
[120]
serial capacity 20.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-1-4"></a>

## Practical quiz

> [!TIP]
> Use deadline 80 ms. Which requests violate it? Explain how an exactly 80 ms response is handled. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.4.md) · [Fresh retry](practice/5.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 6 of 16 in this chapter**
> 📍 Course step 82 of 579 · Current lesson 5.1.4
>
> **[Next → 5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)**
>
> [← Previous · 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-4)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.4.png)

<!-- learning-navigation: end 5.1.4 bottom -->
