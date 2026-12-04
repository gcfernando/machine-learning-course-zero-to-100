<!-- node-id: 20.2; role: topic -->
# Fit a vocabulary on training documents

**By the end of this unit, you can build a text vocabulary without learning from held-out messages.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.2 Text Representation

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Fit a vocabulary on training documents](#lesson-20-2-part-1) · [2. Work it out · Build a text vocabulary without learning from held-out messages](#lesson-20-2-part-2) · [3. Model and app · Why fit a vocabulary only on training documents?](#lesson-20-2-part-3) · [Practice and answers](#lesson-20-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 3 of 10 in this chapter**
> 📍 Course step 353 of 579 · Current lesson 20.2
>
> **[Next → 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)**
>
> [← Previous · 20.1 Preserve text meaning before normalizing it](../01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-2)

<!-- learning-navigation: end 20.2 top -->

</details>

<a id="lesson-20-2-part-1"></a>

<p class="lesson-band"><strong>Topic 20.2 / Steps 1–3 · Fit a vocabulary on training documents</strong></p>

<a id="lesson-20-2-step-1"></a>

## 1. Introduction: build intuition

Suppose a word first appears tomorrow. How does a sentence become a numerical row?

A vocabulary learned from all dates can include future words.

<a id="lesson-20-2-step-2"></a>

## 2. What it is and why it matters

A bag-of-words representation counts vocabulary terms and discards most order. An n-gram preserves a short run of tokens: “not late” differs from its single words. TF-IDF weights terms using frequency within a document and rarity across fitting documents, then may normalize rows. The vocabulary and inverse-document-frequency statistics are fitted on training documents alone.

For training texts “red parcel” and “blue parcel,” there are three vocabulary terms under the selected tokenizer: blue,parcel,red. A query “red parcel” has counts [0,1,1]. An unseen token such as green adds no column under this frozen vocabulary, although parcel still contributes. This is a representational limitation to monitor.

Word2Vec’s CBOW/skip-gram, GloVe and fastText learn static vectors with different objectives; fastText uses subword information. Contextual models such as ELMo/BERT produce token representations that depend on surrounding text. Sentence/document embeddings such as SBERT are trained for sequence-level representations or similarity tasks. Cosine similarity in an embedding space is model evidence, not proof of semantic equivalence, truth or entailment. Choose and version the representation using development retrieval/classification evidence.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Fit vocabularies and document statistics on training documents before transforming held-out messages.

<a id="lesson-20-2-part-2"></a>

<p class="lesson-band"><strong>Topic 20.2 / Steps 4–5 · Work it out · Build a text vocabulary without learning from held-out messages</strong></p>

<a id="lesson-20-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input query — "red parcel". Fitting and representation — Fit a vocabulary on training documents. Checked result — [[0.0, 0.5797, 0.8148]].](../../assets/figures/20-natural-language-processing-nlp/02-text-representation/figures/20-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose a word first appears tomorrow. Use this case to build a text vocabulary without learning from held-out messages.

**Worked reasoning.** Today’s vocabulary cannot contain it by looking ahead. Apply the saved unknown-word policy when it arrives.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>&#x27;red parcel&#x27;</code> |
| Line 4 · <code>training</code> | <code>[&#x27;red parcel&#x27;, &#x27;blue parcel&#x27;]</code> |
| Terminal · final line | <code>[[0.0, 0.5797, 0.8148]]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-2.py) contains

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer
query = "red parcel"
training=["red parcel","blue parcel"]
counts=CountVectorizer().fit(training)
weights=TfidfVectorizer().fit(training)
print(counts.get_feature_names_out().tolist())
print(counts.transform([query]).toarray().tolist())
print(np.round(weights.transform([query]).toarray(),4).tolist())
assert "green" not in counts.vocabulary_
```

Run

```text
python 20-natural-language-processing-nlp/02-text-representation/examples/20-2.py
```

Expected output

```text
['blue', 'parcel', 'red']
[[0, 1, 1]]
[[0.0, 0.5797, 0.8148]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A frozen vocabulary handles later text consistently but can omit new words. Fit IDF and vocabulary inside each permitted development partition. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-20-2-part-3"></a>

<p class="lesson-band"><strong>Topic 20.2 / Steps 6–7 · Model and app · Why fit a vocabulary only on training documents?</strong></p>

<a id="lesson-20-2-step-6"></a>

## 6. Show how to apply the concept to a model

A vocabulary learned from all dates can include future words. Fit it on training text, just as this project freezes its training channel list.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fit it on training text, just as this project freezes its training channel list.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-20-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "green parcel"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-2.md) · [Fresh retry](practice/20-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A vocabulary learned from all dates can include future words. Fit it on training text, just as this project freezes its training channel list.

**Check your understanding.** Why fit a vocabulary only on training documents?

**Try it.** A word appears only in held-out messages. Should it influence the vocabulary used for training?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-2)

**You’re ready to continue when you can build a text vocabulary without learning from held-out messages** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.3 · Classical NLP Methods](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale). There you will test a simple text baseline on an example that challenges its representation.

<!-- learning-navigation: start 20.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 3 of 10 in this chapter**
> 📍 Course step 353 of 579 · Current lesson 20.2
>
> **[Next → 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)**
>
> [← Previous · 20.1 Preserve text meaning before normalizing it](../01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-2)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/02-text-representation/figures/20-2.png)

<!-- learning-navigation: end 20.2 bottom -->
