<!-- node-id: 20.4; role: topic -->
# Trace attention with and without a future mask

**By the end of this unit, you can show which words a causal language model may use at one position.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.4 Neural and Transformer-Based NLP

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Trace attention with and without a future mask](#lesson-20-4-part-1) · [2. Work it out · Show which words a causal language model may use at one position](#lesson-20-4-part-2) · [3. Model and app · Can a future mask rescue a transcript recorded after prediction time?](#lesson-20-4-part-3) · [Practice and answers](#lesson-20-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 5 of 10 in this chapter**
> 📍 Course step 355 of 579 · Current lesson 20.4
>
> **[Next → 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)**
>
> [← Previous · 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-4)

<!-- learning-navigation: end 20.4 top -->

</details>

<a id="lesson-20-4-part-1"></a>

<p class="lesson-band"><strong>Topic 20.4 / Steps 1–3 · Trace attention with and without a future mask</strong></p>

<a id="lesson-20-4-step-1"></a>

## 1. Introduction: build intuition

Cover everything after “will” in “will call tomorrow.” A model predicting the next word at that point can use the prefix, but cannot peek at the hidden suffix. Which tokens may influence the current position?

A language representation of the current event cannot include a transcript created after the call.

<a id="lesson-20-4-step-2"></a>

## 2. What it is and why it matters

An encoder can attend to the whole permitted input. A causal decoder masks future positions while predicting the next token. An encoder–decoder model uses an encoded source and a causal target decoder with cross-attention. RNNs and LSTMs process sequential state; sequence-to-sequence systems can also use attention.

The tiny attention fixture has three declared two-dimensional vectors. For one query position, compute dot products with all keys, divide by the square root of dimension, apply softmax and take a weighted sum of values. The causal version assigns zero weight to positions after the query. These are declared matrices, not pretrained language representations. Positional information, learned Q/K/V maps, multi-head structure, residuals, normalization, feed-forward blocks and training objectives complete practical Transformer architectures.

BERT/RoBERTa/DeBERTa are encoder families, GPT-style models are decoders and T5/BART are encoder–decoder families. Fine-tuning with transformers requires the matching tokenizer, labels, attention masks, disjoint documents, task-specific head, versioned checkpoint and CPU/budget plan. This local attention contract is a bounded runnable bridge without a model download. Training and evaluating a pretrained checkpoint is advanced project work.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Choose masked attention for causal prediction or bidirectional context when the whole input is available.

<a id="lesson-20-4-part-2"></a>

<p class="lesson-band"><strong>Topic 20.4 / Steps 4–5 · Work it out · Show which words a causal language model may use at one position</strong></p>

<a id="lesson-20-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Input query — 1. Fitting and representation — Trace attention with and without a future mask. Checked result — [0.3302, 0.6698].](../../assets/figures/20-natural-language-processing-nlp/04-neural-and-transformer-nlp/figures/20-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** How would you show which words a causal language model may use at one position?

**Worked reasoning.** Cover everything after “will” in “will call tomorrow.” A model predicting the next word at that point can use the prefix, but cannot peek at the hidden suffix.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>1</code> |
| Line 3 · <code>vectors</code> | <code>[[1, 0], [0, 1], [1, 1]]</code> |
| Line 7 · <code>causal</code> | <code>[0.330238, 0.669762, 0]</code> |
| Terminal · final line | <code>[0.3302, 0.6698]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-4.py) contains

```python
import numpy as np
query = 1
vectors=np.array([[1.,0.],[0.,1.],[1.,1.]])
logits=vectors@vectors[query]/np.sqrt(2)
full=np.exp(logits-logits.max());full/=full.sum()
masked=np.where(np.arange(3)<=query,logits,-np.inf)
causal=np.exp(masked-np.max(masked));causal/=causal.sum()
print(np.round(full,4).tolist())
print(np.round(causal,4).tolist())
print(np.round(causal@vectors,4).tolist())
assert np.isclose(causal.sum(),1) and np.all(causal[query+1:]==0)
```

Run

```text
python 20-natural-language-processing-nlp/04-neural-and-transformer-nlp/examples/20-4.py
```

Expected output

```text
[0.1978, 0.4011, 0.4011]
[0.3302, 0.6698, 0.0]
[0.3302, 0.6698]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The causal mask blocks future positions. The attention weights are mechanism values and do not by themselves establish a faithful or causal explanation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-20-4-part-3"></a>

<p class="lesson-band"><strong>Topic 20.4 / Steps 6–7 · Model and app · Can a future mask rescue a transcript recorded after prediction time?</strong></p>

<a id="lesson-20-4-step-6"></a>

## 6. Show how to apply the concept to a model

A language representation of the current event cannot include a transcript created after the call. A future mask cannot fix late source data.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A future mask cannot fix late source data.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-20-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 0`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-4.md) · [Fresh retry](practice/20-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A language representation of the current event cannot include a transcript created after the call. A future mask cannot fix late source data.

**Check your understanding.** Can a future mask rescue a transcript recorded after prediction time?

**Try it.** In a causal language model processing “will call tomorrow,” may the representation at “will” attend to “tomorrow”?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-4)

**You’re ready to continue when you can show which words a causal language model may use at one position** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.5 · Core NLP Tasks](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task). There you will choose an output that matches a language task.

<!-- learning-navigation: start 20.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 5 of 10 in this chapter**
> 📍 Course step 355 of 579 · Current lesson 20.4
>
> **[Next → 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)**
>
> [← Previous · 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-4)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/04-neural-and-transformer-nlp/figures/20-4.png)

<!-- learning-navigation: end 20.4 bottom -->
