<!-- node-id: 32.3; role: topic -->
# Choose an action from an item count

**By the end of this unit, you can apply one simple decision rule to a value on either side of its boundary.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → 32.3 First Prediction Exercise

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 32.3.1 | Section | [Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule) |
| 32.3.2 | Section | [Learn a rule from examples](02-learn-a-rule.md#learn-a-rule-from-examples) |

**Build on the parent lesson.** [32 · Getting Started From Zero](../README.md#getting-started-from-zero) introduces how to run a supplied prediction and explain what the displayed number means.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Choose an action from an item count](#lesson-32-3-part-1) · [2. Work it out · Apply one simple decision rule to a value on either side of its boundary](#lesson-32-3-part-2) · [3. Model and app · How does a cutoff turn a score into an action?](#lesson-32-3-part-3) · [Practice and answers](#lesson-32-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 6 of 10 in this chapter**
> 📍 Course step 499 of 579 · Current lesson 32.3
>
> **[Next → 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)**
>
> [← Previous · 32.2.1 Verify the interpreter and run a script](../02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-3)

<!-- learning-navigation: end 32.3 top -->

</details>

<a id="lesson-32-3-part-1"></a>

<p class="lesson-band"><strong>Topic 32.3 / Steps 1–3 · Choose an action from an item count</strong></p>

<a id="lesson-32-3-step-1"></a>

## 1. Introduction: build intuition

A toy rule flags counts of at least two. Should an order with three items receive a late-delivery warning?

A cutoff turns one number into a decision.

<a id="lesson-32-3-step-2"></a>

## 2. What it is and why it matters

Begin after the counting bridge. A rule is an instruction for deciding. This demonstration uses a cutoff of three items. Two items is below three, three meets the cutoff and four exceeds it. All counts are known when the order arrives.

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Use a threshold on a count when the required action follows a declared cutoff.

<a id="lesson-32-3-part-2"></a>

<p class="lesson-band"><strong>Topic 32.3 / Steps 4–5 · Work it out · Apply one simple decision rule to a value on either side of its boundary</strong></p>

<a id="lesson-32-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Input items is 3. The declared cutoff is 3. The comparison 3 >= 3 prints True.](../../assets/figures/32-getting-started-from-zero/figures/32-3.png)

Orders A through E have one, two, three, four and five items. Start at C, the first bar that reaches three. The chart shows counts available at submission.

<a id="lesson-32-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A toy rule flags counts of at least two. Use this case to apply one simple decision rule to a value on either side of its boundary.

**Worked reasoning.** Count one does not qualify, two does, and three does. Check equality explicitly.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>items</code> | <code>3</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

```python
items = 3
print(items >= 3)
```

The first line stores three under items. The comparison >= means at least. Python prints True when the comparison holds and False otherwise. Save as examples/topic-32.3.py and run python examples/topic-32.3.py. If items is reported as an unknown name, run the assignment line too and check the spelling. The following section turns this comparison into a Yes or No prediction and checks observed outcomes.

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-32-3-part-3"></a>

<p class="lesson-band"><strong>Topic 32.3 / Steps 6–7 · Model and app · How does a cutoff turn a score into an action?</strong></p>

<a id="lesson-32-3-step-6"></a>

## 6. Show how to apply the concept to a model

The same comparison used in the toy rule turns the model’s number into an action. Changing a cutoff can change the decision without changing the model’s estimate.

<details markdown="1"><summary>How the saved training procedure works</summary>

A cutoff turns one number into a decision. Calculate a decision for a recorded request and compare it with the displayed action.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose email and one earlier contact. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 33.0%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

Calculate a decision for a recorded request and compare it with the displayed action.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

</details>

<a id="quiz-32-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz 32.3

> [!TIP]
> For a new order with two items, predict the comparison output before running the changed script. Explain whether it reaches the three-item cutoff. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change one input and check the saved file before rerunning.
</details>

[Worked answer](solutions/32-3.md) · [Fresh retry](practice/32-3.md)

You are ready when your output agrees and you can explain it. Otherwise revisit the example and attempt the fresh retry before opening its answer.

[Begin the section](01-threshold-rule.md)

<a id="lesson-32-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A cutoff turns one number into a decision. Calculate a decision for a recorded request and compare it with the displayed action.

**Check your understanding.** How does a cutoff turn a score into an action?

**Try it.** A fixed rule recommends review at three or more items. What happens for counts 2, 3 and 4?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-3)

**You’re ready to continue when you can apply one simple decision rule to a value on either side of its boundary** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.3.1 · Predict With a Threshold Rule](01-threshold-rule.md#predict-with-a-threshold-rule). There you will apply a threshold rule at, below and above its cutoff.

<!-- learning-navigation: start 32.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 6 of 10 in this chapter**
> 📍 Course step 499 of 579 · Current lesson 32.3
>
> **[Next → 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)**
>
> [← Previous · 32.2.1 Verify the interpreter and run a script](../02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-3)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-3.png)

<!-- learning-navigation: end 32.3 bottom -->
