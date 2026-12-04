<!-- node-id: 4.5; role: topic -->
# Put the evaluation boundary into the workflow
<!-- learning-navigation: start 4.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 11 of 12 in this chapter**
> 📍 Course step 75 of 579 · Current lesson 4.5
>
> **[Next → 4.5.1 Write a decision brief before fitting](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)**
>
> [← Previous · 4.4.5 Choose an action using expected loss](../04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-5)

<!-- learning-navigation: end 4.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Which steps may inspect final-test outcomes? Begin with a measurable project goal, collect records under a documented contract, and define the observation unit, prediction cutoff, label horizon and label delay. Perform predeclared schema, identifier and unit checks before forming a split that matches deployment. Freeze group and time boundaries before decision-driving exploration. A random row split can mix dependent customers or future information.

Use a tiny cleaning example. Training counts are two and six, while a later order has a blank count. The training-only replacement is four, the midpoint between two and six. Freeze it and apply it to the later row. Fitting a replacement after looking at later values would mix development with evaluation.

| Stage | What to keep and check |
|---|---|
| Problem definition | Decision, task, metric, action constraints and simple baseline. |
| Data collection | Source, rights, metadata, times and known limits. |
| Integrity and partitioning | Schema, units, identities and declared group/time split. |
| Development EDA | Inspect distributions and quality using permitted development records. |
| Cleaning | Fit imputers and encoders only in the fitting partition of each fold. |
| Feature engineering | Derive permitted features and fit selection within that same boundary. |
| Model development | Compare baseline/candidates, tune parameters and validate without final-test choices. |
| Final evaluation | Freeze the workflow, open final outcomes once and report metrics/uncertainty. |
| Deployment | Package versioned artifacts, validate requests and define recovery. |
| Monitoring | Check data quality, outcome coverage, utility and incidents with named ownership. |

Predeclared stratified sampling may use labels for allocation. That does not grant permission to inspect held-out outcomes to tune the workflow. Deterministic format checks have a different role from learned transformations. Keep learned scaling, imputation, feature selection, resampling, fitting, calibration and threshold choice on their permitted cohorts. Monitoring can lead back to problem framing or collection. A changed design needs fresh evaluation. CRISP-DM and Microsoft TDSP provide related ways to organize iterative work; this chapter's boundary contract determines what information each step may use.

![Training 2 and 6 → saved replacement 4. Later blank and 100 → 4 and 100. Final outcomes stay outside workflow choices.](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5.png)

 Read the top box first, then follow the arrows. Training 2 and 6 → saved replacement 4. Later blank and 100 → 4 and 100. Final outcomes stay outside workflow choices. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-5.py) contains

```python
training = [2, 6]
saved_replacement = sum(training) / len(training)
print(saved_replacement)
later = [None, 100]
cleaned = [saved_replacement if x is None else x for x in later]
print(cleaned)
print(saved_replacement)
```

Run

```text
python 04-machine-learning-fundamentals/05-lifecycle/examples/4-5.py
```

Expected output

```text
4.0
[4.0, 100]
4.0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-5"></a>

## Practical quiz

> [!TIP]
> Fit a replacement from training counts four and eight. Apply it to later [None,50]. Record the saved value before and after. Name two operations that must stay inside the fitting fold. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-5.md) · [Fresh retry](practice/4-5.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

## Sections

- [4.5.1 — Write a decision brief before fitting](01-decide-if-ml-is-needed.md)
<!-- learning-navigation: start 4.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 11 of 12 in this chapter**
> 📍 Course step 75 of 579 · Current lesson 4.5
>
> **[Next → 4.5.1 Write a decision brief before fitting](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)**
>
> [← Previous · 4.4.5 Choose an action using expected loss](../04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-5)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5.png)

<!-- learning-navigation: end 4.5 bottom -->
