<!-- node-id: 20.6; role: topic -->
# Score complete entity spans separately from tokens

**By the end of this unit, you can score a text prediction using the declared matching rule.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.6 NLP Evaluation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 20.6.1 | Section | [Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters) |

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Score complete entity spans separately from tokens](#lesson-20-6-part-1) · [2. Work it out · Score a text prediction using the declared matching rule](#lesson-20-6-part-2) · [3. Model and app · What annotations are required for entity-span evaluation?](#lesson-20-6-part-3) · [Practice and answers](#lesson-20-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 7 of 10 in this chapter**
> 📍 Course step 357 of 579 · Current lesson 20.6
>
> **[Next → 20.6.1 Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)**
>
> [← Previous · 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-6)

<!-- learning-navigation: end 20.6 top -->

</details>

<a id="lesson-20-6-part-1"></a>

<p class="lesson-band"><strong>Topic 20.6 / Steps 1–3 · Score complete entity spans separately from tokens</strong></p>

<a id="lesson-20-6-step-1"></a>

## 1. Introduction: build intuition

The reference is “West Street” and the prediction is “Street.” An exact-span match fails because the start differs, even though one word matches. What counts as a correct entity?

Entity evaluation requires the original text plus labeled span boundaries.

<a id="lesson-20-6-step-2"></a>

## 2. What it is and why it matters

In “Ada Lane met Acme,” the gold person entity spans characters [0,8) with type PER. A prediction [0,3) recognizes only Ada and fails exact entity matching. At entity level there is one false positive and one false negative. Precision and recall are both zero. Token accuracy can still be high because outside tokens are easy or numerous.

This explicit local protocol requires matching start, end and type. CoNLL-style benchmark evaluation uses its annotation and boundary conventions; follow the selected protocol exactly rather than substituting a token score. State micro/macro aggregation and undefined denominators. An exact boundary with the wrong type also fails.

BLEU compares modified n-gram precision with a brevity penalty under tokenization/reference conventions; chrF uses character n-grams and can be useful for inflection. ROUGE measures reference overlap, often recall-oriented, for summaries. BERTScore compares contextual token representations and depends on its encoder. None alone proves factual consistency, adequacy or utility. Perplexity depends on tokenizer, probability normalization and token count. Human evaluation needs a rubric and uncertainty; LLM judging needs leakage, bias and agreement checks in Chapter 23.5. Report language/length slices and use disjoint documents.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Evaluate complete entities when a partially correct span is unusable downstream.

<a id="lesson-20-6-part-2"></a>

<p class="lesson-band"><strong>Topic 20.6 / Steps 4–5 · Work it out · Score a text prediction using the declared matching rule</strong></p>

<a id="lesson-20-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Input query (0, 3, "PER") predicts only part of the gold entity. Exact entity precision, recall and F1 are 0.0; token accuracy is 0.75.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** How would you score a text prediction using the declared matching rule?

**Worked reasoning.** The reference is “West Street” and the prediction is “Street.” An exact-span match fails because the start differs, even though one word matches.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>[0, 3, &#x27;PER&#x27;]</code> |
| Line 4 · <code>tp</code> | <code>0</code> |
| Line 12 · <code>kind</code> | <code>&#x27;PER&#x27;</code> |
| Terminal · final line | <code>0.75</code> |

</details>

**Run the miniature calculation.**

![The gold person span starts at index 0 and stops before index 8. The prediction stops before index 3 and misses Lane.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/entity-boundary.png)

Both intervals begin at zero in the original text. The gold interval stops before index eight, while the prediction stops before index three. The shorter span fails exact-entity matching even though Ada is recognized.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-6.py) contains

```python
query = (0,3,"PER")
gold={(0,8,"PER")}
predicted={query}
tp=len(gold&predicted)
precision=tp/len(predicted) if predicted else None
recall=tp/len(gold) if gold else None
f1=2*precision*recall/(precision+recall) if precision is not None and recall is not None and precision+recall else 0.0
print(tp,len(predicted)-tp,len(gold)-tp)
print(precision,recall,f1)
tokens=[(0,3),(4,8),(9,12),(13,17)]
actual=["B-PER","I-PER","O","O"]
a,b,kind=query
labels=[("B-"+kind if start==a else "I-"+kind) if a<=start and end<=b else "O" for start,end in tokens]
print(sum(x==y for x,y in zip(actual,labels))/len(tokens))
```

Run

```text
python 20-natural-language-processing-nlp/06-evaluation/examples/20-6.py
```

Expected output

```text
0 1 1
0.0 0.0 0.0
0.75
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

An entity requires the exact span and type. Token accuracy is a diagnostic with a different unit and can obscure boundary errors. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-20-6-part-3"></a>

<p class="lesson-band"><strong>Topic 20.6 / Steps 6–7 · Model and app · What annotations are required for entity-span evaluation?</strong></p>

<a id="lesson-20-6-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Entity evaluation requires the original text plus labeled span boundaries. The two word-like channel categories provide neither.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

The two word-like channel categories provide neither.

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

<a id="quiz-20-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (0,8,"PER")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-6.md) · [Fresh retry](practice/20-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [20.6.1 — Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md)

<a id="lesson-20-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Entity evaluation requires the original text plus labeled span boundaries. The two word-like channel categories provide neither.

**Check your understanding.** What annotations are required for entity-span evaluation?

**Try it.** A reference entity spans “North Road” but the model returns only “Road.” How does exact-span evaluation treat it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-6)

**You’re ready to continue when you can score a text prediction using the declared matching rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.6.1 · Evaluate Multilingual and Document-Level NLP](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters). There you will keep related text fragments together during evaluation.

<!-- learning-navigation: start 20.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 7 of 10 in this chapter**
> 📍 Course step 357 of 579 · Current lesson 20.6
>
> **[Next → 20.6.1 Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)**
>
> [← Previous · 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-6)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6.png)

<!-- learning-navigation: end 20.6 bottom -->
