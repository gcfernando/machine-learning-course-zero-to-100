<!-- node-id: 20.8; role: topic -->
# Choose a library by its task and artifact contract

**By the end of this unit, you can identify the text-processing artifacts that must accompany a trained model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.8 NLP Libraries

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a library by its task and artifact contract](#lesson-20-8-part-1) · [2. Work it out · Identify the text-processing artifacts that must accompany a trained model](#lesson-20-8-part-2) · [3. Model and app · What language-processing artifacts would need to accompany a saved text model?](#lesson-20-8-part-3) · [Practice and answers](#lesson-20-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 10 of 10 in this chapter**
> 📍 Course step 360 of 579 · Current lesson 20.8
>
> **[Next → 21 Computer vision from pixels to deployment contracts](../../21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts)**
>
> [← Previous · 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-8)

<!-- learning-navigation: end 20.8 top -->

</details>

<a id="lesson-20-8-part-1"></a>

<p class="lesson-band"><strong>Topic 20.8 / Steps 1–3 · Choose a library by its task and artifact contract</strong></p>

<a id="lesson-20-8-step-1"></a>

## 1. Introduction: build intuition

If one tokenizer calls email token 4 and another calls it token 9, the same string reaches different weights. What should a library provide for this project?

A saved tokenizer and vocabulary are part of a text model's serving contract, just as the channel order is part of this tabular artifact.

<a id="lesson-20-8-step-2"></a>

## 2. What it is and why it matters

NLTK supplies classical text resources and algorithms, spaCy emphasizes linguistic pipelines and annotations, Gensim supports distributional/topic representations, and Hugging Face transformers/datasets/tokenizers coordinate model, data and tokenization workflows. Sentence-Transformers focuses on sentence/document representation and related training objectives. These projects overlap and evolve; choose using the required task and current official documentation.

A reproducible NLP run records interpreter, package versions, tokenizer/checkpoint identifier and revision, dataset version/rights, split groups, preprocessing, label schema, seed and output/evaluation contract. Some language resources or pretrained weights require separate downloads. Do not assume that installing a library installs or licenses every model. The default local examples in this chapter use standard Python, NumPy and sklearn.

This inspection example reports whether a named package distribution is available without importing a model or accessing a paid service. A missing optional package is an explicit result. It does not silently substitute a different tokenizer or checkpoint. Use the same interpreter for pip installation and the script, and verify any artifact source before loading it.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Choose a library whose tokenizer, model format and outputs can be reproduced at serving time.

<a id="lesson-20-8-part-2"></a>

<p class="lesson-band"><strong>Topic 20.8 / Steps 4–5 · Work it out · Identify the text-processing artifacts that must accompany a trained model</strong></p>

<a id="lesson-20-8-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Input query — "scikit-learn". Fitting and representation — Choose a library by its task and artifact contract. Checked result — available True.](../../assets/figures/20-natural-language-processing-nlp/08-libraries/figures/20-8.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If one tokenizer calls email token 4 and another calls it token 9, the same string reaches different weights. Use this case to identify the text-processing artifacts that must accompany a trained model.

**Worked reasoning.** Save the tokenizer, vocabulary and configuration used for fitting.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.8.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;scikit-learn&#x27;</code> |
| Terminal · final line | <code>available True</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-8.py) contains

```python
from importlib.metadata import version,PackageNotFoundError
query = "scikit-learn"
try:
    installed=version(query)
except PackageNotFoundError:
    installed=None
print(query,installed)
print("available",installed is not None)
```

Run

```text
python 20-natural-language-processing-nlp/08-libraries/examples/20-8.py
```

Expected output

```text
scikit-learn 1.6.1
available True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Availability is environment evidence. It does not establish a model download, task quality, licensing permission or compatibility with every other package. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-20-8-part-3"></a>

<p class="lesson-band"><strong>Topic 20.8 / Steps 6–7 · Model and app · What language-processing artifacts would need to accompany a saved text model?</strong></p>

<a id="lesson-20-8-step-6"></a>

## 6. Show how to apply the concept to a model

A saved tokenizer and vocabulary are part of a text model's serving contract, just as the channel order is part of this tabular artifact.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

A saved tokenizer and vocabulary are part of a text model's serving contract, just as the channel order is part of this tabular artifact.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-20-8"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "numpy"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-8.md) · [Fresh retry](practice/20-8.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A saved tokenizer and vocabulary are part of a text model's serving contract, just as the channel order is part of this tabular artifact.

**Check your understanding.** What language-processing artifacts would need to accompany a saved text model?

**Try it.** Two libraries assign different token IDs to the same text. Which files need to accompany the trained text model?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-8)

**You’re ready to continue when you can identify the text-processing artifacts that must accompany a trained model** on the closing exercise and explain how you checked your answer.

**Next unit.** [21 · Computer Vision (CV)](../../21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts). There you will identify what an image model needs beyond the call form’s two inputs.

<!-- learning-navigation: start 20.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 10 of 10 in this chapter**
> 📍 Course step 360 of 579 · Current lesson 20.8
>
> **[Next → 21 Computer vision from pixels to deployment contracts](../../21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts)**
>
> [← Previous · 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-8)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/08-libraries/figures/20-8.png)

<!-- learning-navigation: end 20.8 bottom -->
