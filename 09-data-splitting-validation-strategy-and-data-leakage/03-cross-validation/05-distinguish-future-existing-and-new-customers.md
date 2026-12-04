<!-- node-id: 9.3.5; role: section -->
# Distinguish future existing and new customers

**By the end of this unit, you can distinguish testing a returning customer from testing a new customer.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.3 Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) → 9.3.5 Compare Existing and New Customers Over Time

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.3 · Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) introduces how to trace which customers are fitted and which are held out in one validation round.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish future existing and new customers](#lesson-9-3-5-part-1) · [2. Work it out · Distinguish testing a returning customer from testing a new customer](#lesson-9-3-5-part-2) · [3. Model and app · Would recognizing a returning customer demonstrate performance on new customers?](#lesson-9-3-5-part-3) · [Practice and answers](#lesson-9-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 11 of 17 in this chapter**
> 📍 Course step 177 of 579 · Current lesson 9.3.5
>
> **[Next → 9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)**
>
> [← Previous · 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-5)

<!-- learning-navigation: end 9.3.5 top -->

</details>

<a id="lesson-9-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 9.3.5 / Steps 1–3 · Distinguish future existing and new customers</strong></p>

<a id="lesson-9-3-5-step-1"></a>

## 1. Introduction: build intuition

Train on a person’s first call and hold out their second. What does February performance mean?

A future opportunity for a known customer and a first opportunity for a new customer are different targets for evaluation.

<a id="lesson-9-3-5-step-2"></a>

## 2. What it is and why it matters

January has training rows for A and B. February has one row for A, already seen, and one for C, new. Existing-customer service should evaluate the later A row with only history available before prediction. New-customer service should evaluate C while preserving customer separation. Mixing both estimates a combined population whose proportions must be stated.

A time split can reuse identities legitimately when the target is future existing customers. A group split can test new identities but fail a future-time claim if fitting includes later records. Enforce both restrictions when the target requires future new customers. Check label availability as well as feature history. The Appendix D pre-call project supplies larger disjoint cohorts.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Evaluate returning and previously unseen customers separately when both types will appear in service.

<a id="lesson-9-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 9.3.5 / Steps 4–5 · Work it out · Distinguish testing a returning customer from testing a new customer</strong></p>

<a id="lesson-9-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![January train A,B. February A already known. February C new. Choose target cohort before fitting.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Train on a person’s first call and hold out their second. Use this case to distinguish testing a returning customer from testing a new customer.

**Worked reasoning.** You are testing a later call for a known customer. Holding out both calls tests a new person.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>january</code> | <code>[[&#x27;A&#x27;, 1], [&#x27;B&#x27;, 1]]</code> |
| Line 2 · <code>february</code> | <code>[[&#x27;A&#x27;, 2], [&#x27;C&#x27;, 2]]</code> |
| Line 5 · <code>new</code> | <code>[[&#x27;C&#x27;, 2]]</code> |
| Terminal · final line | <code>new [(&#x27;C&#x27;, 2)]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.5.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.5.py`.

```python
january = [("A",1),("B",1)]
february = [("A",2),("C",2)]
known = {customer for customer,month in january}
existing = [row for row in february if row[0] in known]
new = [row for row in february if row[0] not in known]
print("existing", existing)
print("new", new)
assert {r[0] for r in january}.isdisjoint(r[0] for r in new)
```

Expected output

```text
existing [('A', 2)]
new [('C', 2)]
```

**Read the result.** A at time 2 is a later encounter with an existing customer. C at time 2 is a new customer. Keep those cases separate when the application must perform well in both situations.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-9-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 9.3.5 / Steps 6–7 · Model and app · Would recognizing a returning customer demonstrate performance on new customers?</strong></p>

<a id="lesson-9-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

No. Define the intended population before choosing the grouping rule.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A future opportunity for a known customer and a first opportunity for a new customer are different targets for evaluation.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-9-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add February B and D. Separate existing and new cohorts and describe a valid mixed claim. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.5.md) · [Fresh retry](practice/9.3.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A future opportunity for a known customer and a first opportunity for a new customer are different targets for evaluation.

**Check your understanding.** Would recognizing a returning customer demonstrate performance on new customers?

**Try it.** For two January opportunities from one customer, what question does holding out only the second opportunity address?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-3-5)

**You’re ready to continue when you can distinguish testing a returning customer from testing a new customer** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.3.6 · Use an Evaluation Sample That Represents the Intended Population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population). There you will choose whether an evaluation average gives equal weight to calls or customers.

<!-- learning-navigation: start 9.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 11 of 17 in this chapter**
> 📍 Course step 177 of 579 · Current lesson 9.3.5
>
> **[Next → 9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)**
>
> [← Previous · 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-5)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.5.png)

<!-- learning-navigation: end 9.3.5 bottom -->
