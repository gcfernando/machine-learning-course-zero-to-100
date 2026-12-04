<!-- node-id: 20.3; role: topic -->
# Build a classical text baseline before adding scale

**By the end of this unit, you can test a simple text baseline on an example that challenges its representation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.3 Classical NLP Methods

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Build a classical text baseline before adding scale](#lesson-20-3-part-1) · [2. Work it out · Test a simple text baseline on an example that challenges its representation](#lesson-20-3-part-2) · [3. Model and app · What would you need before comparing a text classifier with the two-feature model?](#lesson-20-3-part-3) · [Practice and answers](#lesson-20-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 4 of 10 in this chapter**
> 📍 Course step 354 of 579 · Current lesson 20.3
>
> **[Next → 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)**
>
> [← Previous · 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-3)

<!-- learning-navigation: end 20.3 top -->

</details>

<a id="lesson-20-3-part-1"></a>

<p class="lesson-band"><strong>Topic 20.3 / Steps 1–3 · Build a classical text baseline before adding scale</strong></p>

<a id="lesson-20-3-step-1"></a>

## 1. Introduction: build intuition

Compare two messages with similar words but opposite meanings. Can a small bag-of-words baseline answer the question?

A text model needs documents attached to opportunities and available before prediction.

<a id="lesson-20-3-step-2"></a>

## 2. What it is and why it matters

Naive Bayes combines class/token likelihood assumptions. Logistic regression and a linear SVM fit different discriminative objectives on TF-IDF features. A simple baseline is fast to inspect and can reveal mislabeled data, leakage from duplicate documents or tokenization errors.

This fixture fits all three on four synthetic earlier documents. The labels say whether the message describes delay. The new query supplies no fitting outcome. Results are a smoke check, not an estimate of language understanding or future accuracy. Keep documents and source groups disjoint in real evaluation, and include challenging negation and distribution shifts.

For sequence labeling, Hidden Markov Models represent latent state transitions and emissions, while Conditional Random Fields model label-sequence relationships conditional on input. Topic LDA is a generative document-topic model; NMF factorizes nonnegative term weights and BERTopic combines representations/clustering with topic descriptions. These are different from discriminant LDA. N-gram language models estimate token sequences; smoothing reserves probability for unseen events. Perplexity is the exponential of average negative log token probability under a stated tokenizer and denominator. Smoothing and tokenization affect it.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Start with a simple text baseline to learn which changes a more complex model must justify.

<a id="lesson-20-3-part-2"></a>

<p class="lesson-band"><strong>Topic 20.3 / Steps 4–5 · Work it out · Test a simple text baseline on an example that challenges its representation</strong></p>

<a id="lesson-20-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Input query — "late parcel". Fitting and representation — Build a classical text baseline before adding scale. Checked result — LinearSVC 1.](../../assets/figures/20-natural-language-processing-nlp/03-classical-methods/figures/20-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare two messages with similar words but opposite meanings. Use this case to test a simple text baseline on an example that challenges its representation.

**Worked reasoning.** Check the baseline predictions on this pair before attributing an improvement to a more complex model.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 6 · <code>query</code> | <code>&#x27;late parcel&#x27;</code> |
| Line 7 · <code>training</code> | <code>[&#x27;late parcel delay&#x27;, &#x27;delivery very late&#x27;, &#x27;on time parcel&#x27;, &#x27;arrived early today&#x27;]</code> |
| Terminal · final line | <code>LinearSVC 1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-3.py) contains

```python
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
query = "late parcel"
training=["late parcel delay","delivery very late","on time parcel","arrived early today"]
labels=[1,1,0,0]
for classifier in [MultinomialNB(),LogisticRegression(random_state=0),LinearSVC(random_state=0)]:
    model=make_pipeline(TfidfVectorizer(),classifier).fit(training,labels)
    print(type(classifier).__name__,int(model.predict([query])[0]))
```

Run

```text
python 20-natural-language-processing-nlp/03-classical-methods/examples/20-3.py
```

Expected output

```text
MultinomialNB 1
LogisticRegression 1
LinearSVC 1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Inspect the negation query before claiming understanding. Four synthetic texts cannot validate general NLP performance; vocabulary and model are fitted only on the training documents. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-20-3-part-3"></a>

<p class="lesson-band"><strong>Topic 20.3 / Steps 6–7 · Model and app · What would you need before comparing a text classifier with the two-feature model?</strong></p>

<a id="lesson-20-3-step-6"></a>

## 6. Show how to apply the concept to a model

A text model needs documents attached to opportunities and available before prediction. First measure the two-feature tabular baseline.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

First measure the two-feature tabular baseline.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-20-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "arrived early"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-3.md) · [Fresh retry](practice/20-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

> [!TIP]
> [Enumerate an HMM and a globally normalized CRF](../../docs/advanced-depth-workshop.md#hmm) before treating sequence-model names as implemented methods.

<a id="lesson-20-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A text model needs documents attached to opportunities and available before prediction. First measure the two-feature tabular baseline.

**Check your understanding.** What would you need before comparing a text classifier with the two-feature model?

**Try it.** How would you test whether a bag-of-words baseline misses negation before adopting a larger model?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-3)

**You’re ready to continue when you can test a simple text baseline on an example that challenges its representation** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.4 · Neural and Transformer-Based NLP](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask). There you will show which words a causal language model may use at one position.

<!-- learning-navigation: start 20.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 4 of 10 in this chapter**
> 📍 Course step 354 of 579 · Current lesson 20.3
>
> **[Next → 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)**
>
> [← Previous · 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-3)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/03-classical-methods/figures/20-3.png)

<!-- learning-navigation: end 20.3 bottom -->
