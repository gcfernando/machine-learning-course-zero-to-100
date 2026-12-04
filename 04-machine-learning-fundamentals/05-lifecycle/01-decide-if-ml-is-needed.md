<!-- node-id: 4.5.1; role: section -->
# Write a decision brief before fitting
<!-- learning-navigation: start 4.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 12 of 12 in this chapter**
> 📍 Course step 76 of 579 · Current lesson 4.5.1
>
> **[Next → 5 Problem framing and data collection](../../05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection)**
>
> [← Previous · 4.5 Put the evaluation boundary into the workflow](README.md#put-the-evaluation-boundary-into-the-workflow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-5-1)

<!-- learning-navigation: end 4.5.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Would a model improve the decision enough to justify its operation? A warehouse must decide which submitted orders receive a manual delay review. Define the positive outcome as “delivered after the promised deadline.” Predict at order submission. The promised deadline is two days later and final outcome logging can take one more day. Review capacity is three orders per day. Labels for today’s orders mature after that delay, so today’s model check must wait.

Begin with the current process or a declared rule. Suppose a development-day fixture has four candidate alerts scored 0.9, 0.7, 0.7 and 0.2. The capacity is three. Sort descending by score and break ties by stable order ID, fixed before examining outcomes. Review A, B and C. If capacity were two, review A and B. Choosing this cap using final-test outcomes would spend that test in development.

A short decision brief records the action owner, unit, input cutoff, target definition and horizon, outcome delay, class mix, baseline, action costs, capacity, success metric, latency requirements and failure recovery. Record when data are too sparse, labels are selectively observed, or the simple rule already meets the goal. Deployment needs evidence of improvement on representative independent data plus an operational owner and recovery plan. Retirement may be justified when the decision is no longer needed, a simpler rule meets the agreed goal, or monitored harms/costs exceed benefits. Drift alone is a signal to investigate; confirmed performance or utility evidence guides the response.

![Predict at submission → outcome after deadline + delay. Daily review capacity — 3 orders. Review A, B, C; fixed ID rule resolves ties.](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5-1.png)

 Read the top box first, then follow the arrows. Predict at submission → outcome after deadline + delay. Daily review capacity — 3 orders. Review A, B, C; fixed ID rule resolves ties. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-5-1.py) contains

```python
candidates = [("A", .9), ("B", .7), ("C", .7), ("D", .2)]
capacity = 3
ordered = sorted(candidates, key=lambda row: (-row[1], row[0]))
print([row[0] for row in ordered[:capacity]])
print(len(ordered[:capacity]))
```

Run

```text
python 04-machine-learning-fundamentals/05-lifecycle/examples/4-5-1.py
```

Expected output

```text
['A', 'B', 'C']
3
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-5-1"></a>

## Practical quiz

> [!TIP]
> Use review capacity two with candidates Z=.6, Y=.8, X=.6. Apply descending score then ascending ID. List selected IDs. Add a prediction horizon and label-delay sentence to the decision brief. Explain why selected outcomes alone may miss non-reviewed failures. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-5-1.md) · [Fresh retry](practice/4-5-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 12 of 12 in this chapter**
> 📍 Course step 76 of 579 · Current lesson 4.5.1
>
> **[Next → 5 Problem framing and data collection](../../05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection)**
>
> [← Previous · 4.5 Put the evaluation boundary into the workflow](README.md#put-the-evaluation-boundary-into-the-workflow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-5-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5-1.png)

<!-- learning-navigation: end 4.5.1 bottom -->
