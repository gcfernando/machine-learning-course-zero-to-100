<!-- node-id: 32.3.1; role: section -->
# Predict with a threshold rule
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → [32.3 First Prediction Exercise](README.md#choose-an-action-from-an-item-count) → 32.3.1 Predict With a Threshold Rule

<!-- unit-reading-map -->

**In this unit**

[1. Predict with a threshold rule](#lesson-32-3-1-part-1) · [2. Predict with a threshold rule](#lesson-32-3-1-part-2) · [3. What action follows from a probability of 0.33 and a cutoff of 0.1?](#lesson-32-3-1-part-3) · [Practice and answers](#lesson-32-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-32-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 32.3.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-32-3-1-step-1"></a>

## 1. Introduction: build intuition

Will a submitted order arrive late?

A score of about 0.33 exceeds the project's 0.1 threshold. In the worked program, start with <code>items</code> at <code>4</code>. Follow that value to the result in step 5.

<a id="lesson-32-3-1-step-2"></a>

## 2. What it is and why it matters

You will use a small hand-written rule. You need to count from one to five and run the saved hello program. In an order service, the item count is already known when an order is submitted. The eventual delay is known later.

A row describes one order. A column repeats the same kind of information for every row. Count the rows A through E to get five orders.

| Order | Items at submission | Delay observed later | Rule prediction |
|---|---:|---|---|
| A | 1 | No | No |
| B | 2 | No | No |
| C | 3 | Yes | Yes |
| D | 4 | No | Yes |
| E | 5 | Yes | Yes |

Predict Yes for three or more items. For D, four is at least three, so the prediction is Yes. The recorded outcome is No. This is a false alarm. A, B, C and E agree with the recorded outcomes. Counting them gives four correct out of five. These are synthetic demonstration orders.

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-3-1-step-3"></a>

## 3. When and where to use it

Test values below, at and above a threshold when implementing an action rule.

<a id="lesson-32-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 32.3.1 / Steps 4–5 · Predict with a threshold rule</strong></p>

<a id="lesson-32-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![For the worked order with 4 items and cutoff 3, the decision sets prediction to Yes and prints Yes.](../../assets/figures/32-getting-started-from-zero/figures/32-3-1.png)

![Orders A through E have 1, 2, 3, 4 and 5 items. The three-item threshold includes C, D and E.](../../assets/figures/32-getting-started-from-zero/figures/orders.png)

<a id="lesson-32-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 32.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>items</code> | <code>4</code> |
| Line 2 · <code>prediction</code> | <code>&#x27;No&#x27;</code> |
| Terminal · final line | <code>Yes</code> |

**Run the miniature calculation.**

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

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-32-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 32.3.1 / Steps 6–7 · What action follows from a probability of 0.33 and a cutoff of 0.1?</strong></p>

<a id="lesson-32-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Contact, because 0.33 exceeds 0.1. The probability stays about 33%, whether or not you choose that cutoff.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-32-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write down the comparison before trying a different threshold by hand.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

## Practical quiz 32.3.1

<a id="quiz-32-3-1"></a>
Use the same threshold 3 on orders F with 2 items and observed No, G with 3 items and observed No, and H with 6 items and observed Yes. Write predictions, count agreements, then run the decision block for each count. Explain the false alarm. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

A count exactly equal to the threshold qualifies.
</details>

[Worked answer](solutions/32-3-1.md) · [Fresh retry](practice/32-3-1.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<a id="lesson-32-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A score of about 0.33 exceeds the project's 0.1 threshold. Write down the comparison before trying a different threshold by hand.

**Check your understanding.** What action follows from a probability of 0.33 and a cutoff of 0.1?

**Try it.** If the demo policy contacts at probability at least 0.1, what should happen for constructed probabilities 0.09 and 0.10?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-3-1)

**Continue.** [32.3.2 · Learn a rule from examples](02-learn-a-rule.md#learn-a-rule-from-examples). A learned rule uses examples to choose its numbers. Compare its final error with a rule that always uses the training fraction.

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
