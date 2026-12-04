<!-- node-id: 20.5; role: topic -->
# Specify the output contract of a language task

**By the end of this unit, you can choose an output that matches a language task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.5 Core NLP Tasks

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Specify the output contract of a language task](#lesson-20-5-part-1) · [2. Work it out · Choose an output that matches a language task](#lesson-20-5-part-2) · [3. Model and app · How would a text-extraction response differ from the current API response?](#lesson-20-5-part-3) · [Practice and answers](#lesson-20-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 6 of 10 in this chapter**
> 📍 Course step 356 of 579 · Current lesson 20.5
>
> **[Next → 20.6 Score complete entity spans separately from tokens](../06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens)**
>
> [← Previous · 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-5)

<!-- learning-navigation: end 20.5 top -->

</details>

<a id="lesson-20-5-part-1"></a>

<p class="lesson-band"><strong>Topic 20.5 / Steps 1–3 · Specify the output contract of a language task</strong></p>

<a id="lesson-20-5-step-1"></a>

## 1. Introduction: build intuition

Finding names in a message requires names or their character spans. What must a language system return?

Subscription is a scalar probability.

<a id="lesson-20-5-step-2"></a>

## 2. What it is and why it matters

Classification returns labels or scores, while NER returns exact spans and types in the original text. Extraction can return relations or structured fields. Extractive QA selects a source span; generative QA produces text requiring grounding checks. Machine translation maps meaning between languages. Extractive summarization selects source material; abstractive summarization generates a new account whose factual consistency needs review.

Semantic similarity measures a representation-dependent relationship. Natural language inference asks entailment, contradiction or neutrality under a defined protocol. Generation/dialogue systems need conversational context, safe tool/permission boundaries and human utility checks. These output contracts require different datasets and metrics.

This tiny rule extractor recognizes a capitalized two-word person followed by “met” and a capitalized organization. On “Ada Lane met Acme,” the person spans [0,8) and the organization [13,17). A half-open span includes its start and stops before its end. This is a bounded pattern demonstration, not a trained general NER model. Keeping offsets in original text lets a reviewer verify exactly what was returned.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Specify whether the client needs a class, text, spans or scores before choosing a language model.

<a id="lesson-20-5-part-2"></a>

<p class="lesson-band"><strong>Topic 20.5 / Steps 4–5 · Work it out · Choose an output that matches a language task</strong></p>

<a id="lesson-20-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Input query — "Ada Lane met Acme". Fitting and representation — Specify the output contract of a language task. Checked result — ['Ada Lane', 'Acme'].](../../assets/figures/20-natural-language-processing-nlp/05-core-tasks/figures/20-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Finding names in a message requires names or their character spans. Use this case to choose an output that matches a language task.

**Worked reasoning.** A single subscription probability cannot tell the client where a name begins or ends.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;Ada Lane met Acme&#x27;</code> |
| Terminal · final line | <code>[&#x27;Ada Lane&#x27;, &#x27;Acme&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-5.py) contains

```python
import re
query = "Ada Lane met Acme"
pattern=re.compile(r"([A-Z][a-z]+ [A-Z][a-z]+) met ([A-Z][a-z]+)")
match=pattern.search(query)
if not match:
    print([])
else:
    entities=[(match.start(1),match.end(1),"PER"),(match.start(2),match.end(2),"ORG")]
    print(entities)
    print([query[a:b] for a,b,kind in entities])
    assert all(0<=a<b<=len(query) for a,b,kind in entities)
```

Run

```text
python 20-natural-language-processing-nlp/05-core-tasks/examples/20-5.py
```

Expected output

```text
[(0, 8, 'PER'), (13, 17, 'ORG')]
['Ada Lane', 'Acme']
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A rule can fail on lowercase names, new syntax or different languages. The output preserves exact original spans and a declared pattern scope. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-20-5-part-3"></a>

<p class="lesson-band"><strong>Topic 20.5 / Steps 6–7 · Model and app · How would a text-extraction response differ from the current API response?</strong></p>

<a id="lesson-20-5-step-6"></a>

## 6. Show how to apply the concept to a model

Subscription is a scalar probability. Translation, text generation and span extraction each need a different definition of a successful response.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Translation, text generation and span extraction each need a different definition of a successful response.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-20-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Noah Reed met Beta"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-5.md) · [Fresh retry](practice/20-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Subscription is a scalar probability. Translation, text generation and span extraction each need a different definition of a successful response.

**Check your understanding.** How would a text-extraction response differ from the current API response?

**Try it.** Would an endpoint returning one subscription probability be sufficient for a task that extracts names from a message?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-5)

**You’re ready to continue when you can choose an output that matches a language task** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.6 · NLP Evaluation](../06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens). There you will score a text prediction using the declared matching rule.

<!-- learning-navigation: start 20.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 6 of 10 in this chapter**
> 📍 Course step 356 of 579 · Current lesson 20.5
>
> **[Next → 20.6 Score complete entity spans separately from tokens](../06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens)**
>
> [← Previous · 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-5)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/05-core-tasks/figures/20-5.png)

<!-- learning-navigation: end 20.5 bottom -->
