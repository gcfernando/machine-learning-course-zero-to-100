<!-- node-id: 32.3.1; role: section -->
# Predict with a threshold rule
<!-- learning-navigation: start 32.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 7 of 10 in this chapter**
> 📍 Course step 500 of 579 · Current lesson 32.3.1
>
> **[Next → 32.3.2 Learn a rule from examples](02-learn-a-rule.md#learn-a-rule-from-examples)**
>
> [← Previous · 32.3 Choose an action from an item count](README.md#choose-an-action-from-an-item-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-3-1)

<!-- learning-navigation: end 32.3.1 top -->

[Course home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Will a submitted order arrive late? You will use a small hand-written rule. You need to count from one to five and run the saved hello program. In an order service, the item count is already known when an order is submitted. The eventual delay is known later.

A row describes one order. A column repeats the same kind of information for every row. Count the rows A through E to get five orders.

| Order | Items at submission | Delay observed later | Rule prediction |
|---|---:|---|---|
| A | 1 | No | No |
| B | 2 | No | No |
| C | 3 | Yes | Yes |
| D | 4 | No | Yes |
| E | 5 | Yes | Yes |

Predict Yes for three or more items. For D, four is at least three, so the prediction is Yes. The recorded outcome is No. This is a false alarm. A, B, C and E agree with the recorded outcomes. Counting them gives four correct out of five. These are synthetic demonstration orders.

![For the worked order with 4 items and cutoff 3, the decision sets prediction to Yes and prints Yes.](../../assets/figures/32-getting-started-from-zero/figures/32-3-1.png)

![Orders A through E have 1, 2, 3, 4 and 5 items. The three-item threshold includes C, D and E.](../../assets/figures/32-getting-started-from-zero/figures/orders.png)

Look first at order C. Its bar reaches three items, so it qualifies for Yes. The horizontal labels name orders and the vertical numbers count items. The bars show inputs, and the table supplies the outcomes.

```python
items = 4
prediction = "No"
if items >= 3:
    prediction = "Yes"
print(prediction)
```

Expected output

```text
Yes
```

Save this small block as `examples/one_order.py` and run `python examples/one_order.py` from the course root. It prints `Yes`. `items = 4` stores four under the name `items`. Read `>=` as "at least". `if` makes a decision. Its colon starts a block. The four spaces place the next line inside that decision. `print` displays the result. Inspect the intermediate value by adding `print(items)` before the decision. It prints `4` before `Yes`.

The [complete five-order program](../../examples/first_run.py) repeats the decision for each row. Square brackets enclose a list in order. Parentheses group the three fields in each row. `for` repeats its indented lines, placing one row's fields under the names `order`, `items`, and `observed`. `append` adds a prediction to the end of a list. `==` compares two values. When they agree, `correct = correct + 1` adds one to the running count. `len(orders)` counts the rows. `assert` checks a condition and stops if it is false. Run `python examples/first_run.py`.

```text
A 1 No No
B 2 No No
C 3 Yes Yes
D 4 Yes No
E 5 Yes Yes
Correct: 4 of 5
```

Change `items = 4` to `items = 2` in one_order.py. Predict the output, then run it. You should get No. If you see an IndentationError, restore four spaces before the line inside `if`. Use item count as an input because it exists at submission time. Using the eventual delay as an input would reveal the answer. Next you will choose a rule using training rows, then check it on separate evaluation rows.

## Practical quiz 32.3.1

<a id="quiz-32-3-1"></a>
Use the same threshold 3 on orders F with 2 items and observed No, G with 3 items and observed No, and H with 6 items and observed Yes. Write predictions, count agreements, then run the decision block for each count. Explain the false alarm. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

A count exactly equal to the threshold qualifies.
</details>

[Worked answer](solutions/32-3-1.md) · [Fresh retry](practice/32-3-1.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<!-- learning-navigation: start 32.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 7 of 10 in this chapter**
> 📍 Course step 500 of 579 · Current lesson 32.3.1
>
> **[Next → 32.3.2 Learn a rule from examples](02-learn-a-rule.md#learn-a-rule-from-examples)**
>
> [← Previous · 32.3 Choose an action from an item count](README.md#choose-an-action-from-an-item-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-3-1)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-3-1.png)

<!-- learning-navigation: end 32.3.1 bottom -->
