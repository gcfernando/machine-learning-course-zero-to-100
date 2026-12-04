<!-- node-id: 25.5; role: topic -->
# Apply one design method to different use cases

**By the end of this unit, you can adapt an application contract when the decision changes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → 25.5 Classic System Design Case Studies

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25 · Machine Learning System Design](../README.md#machine-learning-system-design) introduces how to trace a decision deadline through the pieces of a prediction service.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Apply one design method to different use cases](#lesson-25-5-part-1) · [2. Work it out · Adapt an application contract when the decision changes](#lesson-25-5-part-2) · [3. Model and app · What changes when transferring the call-service design to image input?](#lesson-25-5-part-3) · [Practice and answers](#lesson-25-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 7 of 7 in this chapter**
> 📍 Course step 422 of 579 · Current lesson 25.5
>
> **[Next → 26 MLOps and Machine Learning Engineering](../../26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering)**
>
> [← Previous · 25.4.1 Calculate capacity and bound the queue](../04-service-requirements/01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-5)

<!-- learning-navigation: end 25.5 top -->

</details>

<a id="lesson-25-5-part-1"></a>

<p class="lesson-band"><strong>Topic 25.5 / Steps 1–3 · Apply one design method to different use cases</strong></p>

<a id="lesson-25-5-step-1"></a>

## 1. Introduction: build intuition

How does the architecture change with the decision?

Change the input or output contract only after specifying the new decision.

<a id="lesson-25-5-step-2"></a>

## 2. What it is and why it matters

Recommendation feeds and search use retrieval plus ranking;ads CTR predicts a probability before an impression decision. Fraud systems face rare events,review capacity and delayed outcomes. Spam/moderation needs appeal paths and safety evaluation. ETA and demand forecasting require temporal backtests. Visual search couples embedding and index versions. RAG assistants add retrieval permissions,grounding and prompt-injection boundaries.

For each case,write the prediction cutoff,label horizon,action,baseline,metric and failure fallback. The tiny feed first retrieves three candidates,then applies a score and a category-diversity constraint. A different business objective could produce a different list. Evaluate exposure and feedback loops,not only the ranking score.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Reuse design questions across applications but redefine candidates, outputs and evaluation for the new decision.

<a id="lesson-25-5-part-2"></a>

<p class="lesson-band"><strong>Topic 25.5 / Steps 4–5 · Work it out · Adapt an application contract when the decision changes</strong></p>

<a id="lesson-25-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Retrieved A.9books,B.8books,C.7food. Rank by score. One result per category. Final A,C.](../../assets/figures/25-machine-learning-system-design/05-case-studies/figures/25.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Returning a ranked list requires item identifiers, an ordering and a defined list length. Use this case to adapt an application contract when the decision changes.

**Worked reasoning.** A single contact flag cannot express which item comes second.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidates</code> | <code>[[&#x27;A&#x27;, 0.9, &#x27;books&#x27;], [&#x27;B&#x27;, 0.8, &#x27;books&#x27;], [&#x27;C&#x27;, 0.7, &#x27;food&#x27;]]</code> |
| Terminal · final line | <code>[&#x27;A&#x27;, &#x27;C&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.5.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/05-case-studies/examples/25.5.py`.

```python
candidates = [("A",.9,"books"),("B",.8,"books"),("C",.7,"food")]
selected = []
seen_categories = set()
for item,score,category in sorted(candidates,key=lambda r:-r[1]):
    if category not in seen_categories:
        selected.append(item)
        seen_categories.add(category)
print(selected)
```

Expected output

```text
['A', 'C']
```

**Read the result.** The returned list contains A and C. Checking the one-per-category rule explains why B can lose its place despite its higher individual ranking.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-25-5-part-3"></a>

<p class="lesson-band"><strong>Topic 25.5 / Steps 6–7 · Model and app · What changes when transferring the call-service design to image input?</strong></p>

<a id="lesson-25-5-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Change the input or output contract only after specifying the new decision. An image or transcript has different collection and timing needs.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

An image or transcript has different collection and timing needs.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-25-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Raise C score to.95. What list results under the same diversity policy? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.5.md) · [Fresh retry](practice/25.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-25-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Change the input or output contract only after specifying the new decision. An image or transcript has different collection and timing needs.

**Check your understanding.** What changes when transferring the call-service design to image input?

**Try it.** How would the output contract change when replacing a single contact recommendation with a ranked list of actions?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-5)

**You’re ready to continue when you can adapt an application contract when the decision changes** on the closing exercise and explain how you checked your answer.

**Next unit.** [26 · MLOps and Machine Learning Engineering](../../26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering). There you will identify the artifacts needed to reproduce or roll back a model release.

<!-- learning-navigation: start 25.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 7 of 7 in this chapter**
> 📍 Course step 422 of 579 · Current lesson 25.5
>
> **[Next → 26 MLOps and Machine Learning Engineering](../../26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering)**
>
> [← Previous · 25.4.1 Calculate capacity and bound the queue](../04-service-requirements/01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-5)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/05-case-studies/figures/25.5.png)

<!-- learning-navigation: end 25.5 bottom -->
