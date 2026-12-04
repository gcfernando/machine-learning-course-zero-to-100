<!-- node-id: 20.1; role: topic -->
# Preserve text meaning before normalizing it

**By the end of this unit, you can check whether a text-cleaning choice preserves meaning.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.1 Text Preprocessing

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Preserve text meaning before normalizing it](#lesson-20-1-part-1) · [2. Work it out · Check whether a text-cleaning choice preserves meaning](#lesson-20-1-part-2) · [3. Model and app · When can text normalization discard useful information?](#lesson-20-1-part-3) · [Practice and answers](#lesson-20-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 2 of 10 in this chapter**
> 📍 Course step 352 of 579 · Current lesson 20.1
>
> **[Next → 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)**
>
> [← Previous · 20 Natural language processing](../README.md#natural-language-processing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-1)

<!-- learning-navigation: end 20.1 top -->

</details>

<a id="lesson-20-1-part-1"></a>

<p class="lesson-band"><strong>Topic 20.1 / Steps 1–3 · Preserve text meaning before normalizing it</strong></p>

<a id="lesson-20-1-step-1"></a>

## 1. Introduction: build intuition

Read “will subscribe” and “will not subscribe” aloud. What counts as the same visible word?

Lowercasing can be sensible for declared channel names.

<a id="lesson-20-1-step-2"></a>

## 2. What it is and why it matters

The final letter in cafe with an accent can be stored as one precomposed character or an e followed by a combining accent. Unicode NFC normalization makes these canonically equivalent forms comparable. It does not authorize discarding accents or translating scripts. Case, punctuation, numbers, URLs and emojis can carry task information, so define a policy for each.

This classical-tokenization fixture normalizes NFC, lowercases and extracts word-like runs. The combining form Cafe\u0301 becomes a single accented final character. The code prints escaped text so its underlying representation is inspectable in an ASCII terminal. It keeps numerical runs and drops punctuation under the stated toy policy. A contraction may split, so inspect it before using the tokenizer for sentiment or extraction.

Word, character and subword tokenizers define different units. BPE merges frequent symbol pairs, WordPiece uses a learned vocabulary and SentencePiece can operate directly on raw text with BPE or unigram models. Stop-word removal, Porter/Snowball stemming and lemmatization may support classical retrieval or classification, but dropping “not” can reverse meaning. Part-of-speech tags and dependency parses provide grammatical structure through separate models. Pretrained Transformer pipelines usually require the model’s own tokenizer and normalization contract; arbitrary stemming or stop-word stripping can invalidate its inputs. Keep original text for offsets and audit.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Normalize only distinctions that can be discarded for the task. Test negation and case-sensitive terms.

<a id="lesson-20-1-part-2"></a>

<p class="lesson-band"><strong>Topic 20.1 / Steps 4–5 · Work it out · Check whether a text-cleaning choice preserves meaning</strong></p>

<a id="lesson-20-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input query — "Cafe\u0301 parcel 12!". Fitting and representation — Preserve text meaning before normalizing it. Checked result — 16 15.](../../assets/figures/20-natural-language-processing-nlp/01-text-preprocessing/figures/20-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Read “will subscribe” and “will not subscribe” aloud. Use this case to check whether a text-cleaning choice preserves meaning.

**Worked reasoning.** Dropping “not” would make their remaining words identical and erase a critical difference.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;Café parcel 12!&#x27;</code> |
| Line 3 · <code>normalized</code> | <code>&#x27;café parcel 12!&#x27;</code> |
| Line 4 · <code>tokens</code> | <code>[&#x27;café&#x27;, &#x27;parcel&#x27;, &#x27;12&#x27;]</code> |
| Terminal · final line | <code>16 15</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-1.py) contains

```python
import unicodedata,re
query = "Cafe\u0301 parcel 12!"
normalized=unicodedata.normalize("NFC",query).lower()
tokens=re.findall(r"\w+",normalized)
print(normalized.encode("unicode_escape").decode("ascii"))
print([t.encode("unicode_escape").decode("ascii") for t in tokens])
print(len(query),len(normalized))
assert unicodedata.normalize("NFC",normalized)==normalized
```

Run

```text
python 20-natural-language-processing-nlp/01-text-preprocessing/examples/20-1.py
```

Expected output

```text
caf\xe9 parcel 12!
['caf\\xe9', 'parcel', '12']
16 15
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The declared tokenizer is a small classical policy. Preserve the raw string and offsets; a pretrained model requires its matching tokenizer contract. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-20-1-part-3"></a>

<p class="lesson-band"><strong>Topic 20.1 / Steps 6–7 · Model and app · When can text normalization discard useful information?</strong></p>

<a id="lesson-20-1-step-6"></a>

## 6. Show how to apply the concept to a model

Lowercasing can be sensible for declared channel names. In free text, changing case can erase meaningful distinctions.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

In free text, changing case can erase meaningful distinctions.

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

<a id="quiz-20-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Not late, parcel 2."`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-1.md) · [Fresh retry](practice/20-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Lowercasing can be sensible for declared channel names. In free text, changing case can erase meaningful distinctions.

**Check your understanding.** When can text normalization discard useful information?

**Try it.** In a text miniature, compare “late” and “not late.” What could go wrong if preprocessing drops the word “not”?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-1)

**You’re ready to continue when you can check whether a text-cleaning choice preserves meaning** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.2 · Text Representation](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents). There you will build a text vocabulary without learning from held-out messages.

<!-- learning-navigation: start 20.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 2 of 10 in this chapter**
> 📍 Course step 352 of 579 · Current lesson 20.1
>
> **[Next → 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)**
>
> [← Previous · 20 Natural language processing](../README.md#natural-language-processing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-1)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/01-text-preprocessing/figures/20-1.png)

<!-- learning-navigation: end 20.1 bottom -->
