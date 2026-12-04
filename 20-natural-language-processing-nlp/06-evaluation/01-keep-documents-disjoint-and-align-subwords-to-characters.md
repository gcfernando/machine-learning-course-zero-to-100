<!-- node-id: 20.6.1; role: section -->
# Keep documents disjoint and align subwords to characters

**By the end of this unit, you can keep related text fragments together during evaluation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → [20.6 NLP Evaluation](README.md#score-complete-entity-spans-separately-from-tokens) → 20.6.1 Evaluate Multilingual and Document-Level NLP

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20.6 · NLP Evaluation](README.md#score-complete-entity-spans-separately-from-tokens) introduces how to score a text prediction using the declared matching rule.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Keep documents disjoint and align subwords to characters](#lesson-20-6-1-part-1) · [2. Work it out · Keep related text fragments together during evaluation](#lesson-20-6-1-part-2) · [3. Model and app · Which unit should be kept together when assessing a span extractor on new documents?](#lesson-20-6-1-part-3) · [Practice and answers](#lesson-20-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 8 of 10 in this chapter**
> 📍 Course step 358 of 579 · Current lesson 20.6.1
>
> **[Next → 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)**
>
> [← Previous · 20.6 Score complete entity spans separately from tokens](README.md#score-complete-entity-spans-separately-from-tokens)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-6-1)

<!-- learning-navigation: end 20.6.1 top -->

</details>

<a id="lesson-20-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 20.6.1 / Steps 1–3 · Keep documents disjoint and align subwords to characters</strong></p>

<a id="lesson-20-6-1-step-1"></a>

## 1. Introduction: build intuition

Cut one message into overlapping windows. Can pieces of the same document leak across partitions?

To assess entity extraction keep whole documents together, much as paired calls stay with their customer.

<a id="lesson-20-6-1-step-2"></a>

## 2. What it is and why it matters

Split at the unit of deployment: document, author, source group or time as appropriate. Repeated passages and translations can connect nominally different rows. Record the grouping rule, check cross-split overlap and use contamination audits before trusting a benchmark result.

Subword labels need alignment back to the original text. For “Ada Lane,” tokens Ada, La and ##ne correspond to character ranges [0,3),[4,6),[6,8). A person spanning all three pieces maps to [0,8), preserving the space in the original text. Special/padding tokens need an explicit ignore mask. Do not score a word several times merely because a tokenizer split it.

The fixture checks disjoint source IDs and summarizes exact-span correctness by language and input-length bucket on four independent evaluation documents. Its correctness flags are supplied diagnostic outcomes, not a trained model's achievement. Real translation, summary and labeling tasks need their meaningful metrics and independent human checks. Translation adequacy, summary factuality and entity boundaries do not share one universal score. Report small denominators before comparing slices.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Keep source documents together during splitting and preserve character offsets when tokenization divides words.

<a id="lesson-20-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 20.6.1 / Steps 4–5 · Work it out · Keep related text fragments together during evaluation</strong></p>

<a id="lesson-20-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Input query — 5. Fitting and representation — Keep documents disjoint and align subwords to characters. Checked result — 0 8.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Cut one message into overlapping windows. Use this case to keep related text fragments together during evaluation.

**Worked reasoning.** They still share words and the same original document. Assign them to the same split before scoring performance on unseen messages.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>5</code> |
| Line 8 · <code>short</code> | <code>[[&#x27;eval-en-c&#x27;, &#x27;en&#x27;, 4, 1], [&#x27;eval-sv-e&#x27;, &#x27;sv&#x27;, 3, 1]]</code> |
| Line 10 · <code>subword_offsets</code> | <code>[[0, 3], [4, 6], [6, 8]]</code> |
| Terminal · final line | <code>0 8</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-6-1.py) contains

```python
query = 5
train_sources={"train-en-a","train-sv-b"}
evaluation=[("eval-en-c","en",4,1),("eval-en-d","en",9,0),("eval-sv-e","sv",3,1),("eval-sv-f","sv",12,0)]
assert train_sources.isdisjoint(row[0] for row in evaluation)
for language in ["en","sv"]:
    rows=[r for r in evaluation if r[1]==language]
    print(language,sum(r[3] for r in rows),len(rows))
short=[r for r in evaluation if r[2]<=query]
print("short",sum(r[3] for r in short),len(short))
subword_offsets=[(0,3),(4,6),(6,8)]
print(min(a for a,b in subword_offsets),max(b for a,b in subword_offsets))
```

Run

```text
python 20-natural-language-processing-nlp/06-evaluation/examples/20-6-1.py
```

Expected output

```text
en 1 2
sv 1 2
short 2 2
0 8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The length threshold is a predeclared reporting slice. Per-language and length denominators remain visible; they cannot establish broad multilingual fairness from four cases. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-20-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 20.6.1 / Steps 6–7 · Model and app · Which unit should be kept together when assessing a span extractor on new documents?</strong></p>

<a id="lesson-20-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Keep the entire document together. Track subword offsets in the original text so that predicted and actual entity spans can be compared on the same characters.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Subwords need offsets into the original text.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-20-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 10`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-6-1.md) · [Fresh retry](practice/20-6-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** To assess entity extraction keep whole documents together, much as paired calls stay with their customer. Subwords need offsets into the original text.

**Check your understanding.** Which unit should be kept together when assessing a span extractor on new documents?

**Try it.** One message is tokenized into ten overlapping chunks. How should those chunks be split across training and evaluation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-6-1)

**You’re ready to continue when you can keep related text fragments together during evaluation** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.7 · Speech and Audio Processing (Optional)](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model). There you will calculate audio duration from a sample count and a sampling rate.

<!-- learning-navigation: start 20.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 8 of 10 in this chapter**
> 📍 Course step 358 of 579 · Current lesson 20.6.1
>
> **[Next → 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)**
>
> [← Previous · 20.6 Score complete entity spans separately from tokens](README.md#score-complete-entity-spans-separately-from-tokens)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-6-1)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6-1.png)

<!-- learning-navigation: end 20.6.1 bottom -->
