<!-- node-id: 12.4; role: topic -->
# Compute support, confidence and lift from baskets

**By the end of this unit, you can calculate a conditional rule frequency using the right baskets.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → 12.4 Association Rule Mining

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12 · Unsupervised Learning](../README.md#unsupervised-learning) introduces how to select a useful question that can be studied without subscription labels.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Compute support, confidence and lift from baskets](#lesson-12-4-part-1) · [2. Work it out · Calculate a conditional rule frequency using the right baskets](#lesson-12-4-part-2) · [3. Model and app · How would you distinguish the joint frequency of email and subscription from the conditional frequency?](#lesson-12-4-part-3) · [Practice and answers](#lesson-12-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 21 of 23 in this chapter**
> 📍 Course step 239 of 579 · Current lesson 12.4
>
> **[Next → 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)**
>
> [← Previous · 12.3.4 Compare novelty alerts under a fixed queue budget](../03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-4)

<!-- learning-navigation: end 12.4 top -->

</details>

<a id="lesson-12-4-part-1"></a>

<p class="lesson-band"><strong>Topic 12.4 / Steps 1–3 · Compute support, confidence and lift from baskets</strong></p>

<a id="lesson-12-4-step-1"></a>

## 1. Introduction: build intuition

If two baskets contain both items and five contain A, the fraction with B among baskets containing A is two fifths. Does buying bread predict buying milk?

Fifteen email subscriptions support a joint event.

<a id="lesson-12-4-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Does buying bread predict buying milk? Four baskets are {bread,milk}, {bread,milk}, {bread}, {eggs}. Bread appears in three baskets, milk in two and both in two. Support of the joint itemset is two out of four, or 0.5. Confidence of bread implies milk is two out of three. Divide by milk’s overall frequency 0.5 to get lift 4/3. Lift above one indicates association relative to the marginal frequency; it does not establish a causal recommendation benefit.

Apriori generates candidates level by level and prunes supersets of infrequent itemsets. FP-Growth compresses transaction prefixes in an FP-tree and mines patterns without Apriori’s candidate generation; speed depends on data and implementation. Eclat intersects transaction-ID sets. Sequential pattern mining additionally retains order and timing. Keep transaction units and denominators explicit. A zero antecedent count makes confidence undefined. A zero consequent frequency makes lift undefined. Test recommendations offline and under deployment feedback before claiming sales impact.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use basket association measures for co-occurrence. Treat causal interpretations as a separate question.

<a id="lesson-12-4-part-2"></a>

<p class="lesson-band"><strong>Topic 12.4 / Steps 4–5 · Work it out · Calculate a conditional rule frequency using the right baskets</strong></p>

<a id="lesson-12-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![Input or setting - "bread". Method - Compute support, confidence and lift from baskets. Checked result - 2 4 0.5.](../../assets/figures/12-unsupervised-learning/04-association-rules/figures/12-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two baskets contain both items and five contain A, the fraction with B among baskets containing A is two fifths. Use this case to calculate a conditional rule frequency using the right baskets.

**Worked reasoning.** Reversing the rule changes the denominator.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>&#x27;bread&#x27;</code> |
| Line 3 · <code>antecedent</code> | <code>3</code> |
| Line 8 · <code>lift</code> | <code>1.33333</code> |
| Terminal · final line | <code>0.6667 1.3333</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-4.py) contains

```python
query = "bread"
baskets=[{"bread","milk"},{"bread","milk"},{"bread"},{"eggs"}]
antecedent=sum(query in b for b in baskets)
consequent=sum("milk" in b for b in baskets)
joint=sum(query in b and "milk" in b for b in baskets)
support=joint/len(baskets)
confidence=joint/antecedent if antecedent else None
lift=confidence/(consequent/len(baskets)) if confidence is not None and consequent else None
print(joint,len(baskets),round(support,4))
print(round(confidence,4) if confidence is not None else None,round(lift,4) if lift is not None else None)
assert joint<=antecedent and joint<=consequent
```

Run

```text
python 12-unsupervised-learning/04-association-rules/examples/12-4.py
```

Expected output

```text
2 4 0.5
0.6667 1.3333
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Support uses all baskets; confidence uses antecedent baskets. An empty antecedent denominator is undefined, not zero-confidence evidence. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-12-4-part-3"></a>

<p class="lesson-band"><strong>Topic 12.4 / Steps 6–7 · Model and app · How would you distinguish the joint frequency of email and subscription from the conditional frequency?</strong></p>

<a id="lesson-12-4-step-6"></a>

## 6. Show how to apply the concept to a model

Fifteen email subscriptions support a joint event. Divide by the correct population before calling the result support, confidence or lift.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Divide by the correct population before calling the result support, confidence or lift.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-12-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "eggs"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-4.md) · [Fresh retry](practice/12-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fifteen email subscriptions support a joint event. Divide by the correct population before calling the result support, confidence or lift.

**Check your understanding.** How would you distinguish the joint frequency of email and subscription from the conditional frequency?

**Try it.** In a basket miniature, 4 of 10 baskets contain A, 3 contain B, and 2 contain both. Find confidence for A → B and lift.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-4)

**You’re ready to continue when you can calculate a conditional rule frequency using the right baskets** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.5 · Density Estimation](../05-density-estimation/README.md#fit-a-density-and-keep-its-units). There you will distinguish a probability density from probability over an interval.

<!-- learning-navigation: start 12.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 21 of 23 in this chapter**
> 📍 Course step 239 of 579 · Current lesson 12.4
>
> **[Next → 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)**
>
> [← Previous · 12.3.4 Compare novelty alerts under a fixed queue budget](../03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/04-association-rules/figures/12-4.png)

<!-- learning-navigation: end 12.4 bottom -->
