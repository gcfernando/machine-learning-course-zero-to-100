<!-- node-id: 4.4.5; role: section -->
# Choose an action using expected loss

**By the end of this unit, you can compare actions by combining outcome probabilities with their costs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.4 Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) → 4.4.5 Expected Risk, Decisions and Learning Theory

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.4 · Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) introduces how to assign distinct roles to the data used to choose and to judge a model.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Choose an action using expected loss](#lesson-4-4-5-part-1) · [2. Work it out · Compare actions by combining outcome probabilities with their costs](#lesson-4-4-5-part-2) · [3. Model and app · With 29 true contacts and 67 false contacts, how many utility points did the frozen policy earn?](#lesson-4-4-5-part-3) · [Practice and answers](#lesson-4-4-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 10 of 12 in this chapter**
> 📍 Course step 74 of 579 · Current lesson 4.4.5
>
> **[Next → 4.5 Put the evaluation boundary into the workflow](../05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow)**
>
> [← Previous · 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-5)

<!-- learning-navigation: end 4.4.5 top -->

</details>

<a id="lesson-4-4-5-part-1"></a>

<p class="lesson-band"><strong>Section 4.4.5 / Steps 1–3 · Choose an action using expected loss</strong></p>

<a id="lesson-4-4-5-step-1"></a>

## 1. Introduction: build intuition

In an illustrative decision, a one-in-four chance of a loss of eight gives an expected loss of two. Should a predicted event probability directly determine an action?

Translate probabilities into actions with declared consequences for true and false decisions.

<a id="lesson-4-4-5-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Should a predicted event probability directly determine an action? Imagine a calibrated late probability of 0.30 for an order. Calibration means probabilities correspond to observed frequencies in the relevant population; later lessons test it. If a false alarm costs one point and missing a late order costs four, choosing alert has expected cost 0.70 times one, or 0.70 points. Choosing no alert costs 0.30 times four, or 1.20 points. Alert minimizes expected loss under that declared cost table. Change false-alarm cost to four and miss cost to one. The two expected costs become 2.80 and 0.30, so no alert wins. Correct decisions use both probabilities and consequences.

**Expected risk** averages loss over a declared population or its distribution. **Empirical risk** averages over observed examples. Suppose the observed labels are one, zero and zero. Always alert makes two false alarms. Under the first costs, empirical loss is 2/3 points. Always no alert makes one miss, averaging 4/3. These empirical counts can differ from the population risks because the fitting sample is finite or unrepresentative.

A **Bayes decision rule** minimizes conditional expected loss given the input when the relevant true conditional probabilities and cost table are known. With zero cost for correct decisions, alert when p times miss cost exceeds (1-p) times false-alarm cost. Decide ties in advance. A probability estimated from data can be inaccurate, so assess reliability and utility on development data and freeze the policy before final evaluation.

Three distinctions guide advanced study. Generalization concerns new-case performance. **Identifiability** asks whether the assumed data distribution can uniquely determine a parameter or causal quantity. Two parameters that always produce the same observations are observationally indistinguishable. **Consistency** describes convergence toward the target quantity or optimal risk as sample size grows under stated assumptions. A consistent method can still be inaccurate on a small sample. Sample complexity asks how much data suffices for a stated tolerance and confidence; generalization bounds formalize sufficient conditions for particular classes. A finite example is an illustration, not a proof of convergence.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Use expected loss when different mistakes have different consequences. A default probability cutoff need not reflect those consequences.

<a id="lesson-4-4-5-part-2"></a>

<p class="lesson-band"><strong>Section 4.4.5 / Steps 4–5 · Work it out · Compare actions by combining outcome probabilities with their costs</strong></p>

<a id="lesson-4-4-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Probability late 0.30 — probability on time 0.70. Costs FP 1 / FN 4 → alert cost 0.70. Costs FP 4 / FN 1 → no-alert cost 0.30.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-5.png)

 Read the top box first, then follow the arrows. Probability late 0.30 — probability on time 0.70. Costs FP 1 / FN 4 → alert cost 0.70. Costs FP 4 / FN 1 → no-alert cost 0.30. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In an illustrative decision, a one-in-four chance of a loss of eight gives an expected loss of two. Use this case to compare actions by combining outcome probabilities with their costs.

**Worked reasoning.** Compare actions in the same cost units before choosing.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>p</code> | <code>0.3</code> |
| Terminal · final line | <code>2 1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-5.py) contains

```python
p = 0.30
for false_alarm, miss in [(1, 4), (4, 1)]:
    alert_risk = (1-p) * false_alarm
    no_alert_risk = p * miss
    print(round(alert_risk, 2), round(no_alert_risk, 2))
labels = [1, 0, 0]
print(sum(y == 0 for y in labels), sum(y == 1 for y in labels))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-5.py
```

Expected output

```text
0.7 1.2
2.8 0.3
2 1
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-4-4-5-part-3"></a>

<p class="lesson-band"><strong>Section 4.4.5 / Steps 6–7 · Model and app · With 29 true contacts and 67 false contacts, how many utility points did the frozen policy earn?</strong></p>

<a id="lesson-4-4-5-step-6"></a>

## 6. Show how to apply the concept to a model

Using this exercise’s rewards gives 29 × 5 − 67 × 2 = 11 points. The result depends on the specified costs.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Translate probabilities into actions with declared consequences for true and false decisions.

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

<a id="quiz-4-4-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> An order has late probability 0.20. Use false-alarm cost one and miss cost six. Compute both expected costs and choose an action. Explain whether these two costs alone prove that the probability estimate is reliable. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-5.md) · [Fresh retry](practice/4-4-5.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-4-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Translate probabilities into actions with declared consequences for true and false decisions.

**Check your understanding.** With 29 true contacts and 67 false contacts, how many utility points did the frozen policy earn?

**Try it.** In a constructed decision, contacting costs one unit and missing a subscription costs five. At probability 0.3, which action has lower expected cost if contacting avoids that loss?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4-5)

**You’re ready to continue when you can compare actions by combining outcome probabilities with their costs** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.5 · The Machine Learning Lifecycle](../05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow). There you will keep model selection separate from final evaluation throughout a project.

<!-- learning-navigation: start 4.4.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 10 of 12 in this chapter**
> 📍 Course step 74 of 579 · Current lesson 4.4.5
>
> **[Next → 4.5 Put the evaluation boundary into the workflow](../05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow)**
>
> [← Previous · 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-5)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-5.png)

<!-- learning-navigation: end 4.4.5 bottom -->
