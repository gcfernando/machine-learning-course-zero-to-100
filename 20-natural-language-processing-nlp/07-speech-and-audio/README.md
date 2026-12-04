<!-- node-id: 20.7; role: topic -->
# Inspect the sampling contract before a speech model

**By the end of this unit, you can calculate audio duration from a sample count and a sampling rate.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [20 Natural Language Processing (NLP)](../README.md#natural-language-processing) → 20.7 Speech and Audio Processing (Optional)

**Before you begin.** [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) · [18.5 · Carry a state through ordered inputs](../../18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

**Build on the parent lesson.** [20 · Natural Language Processing (NLP)](../README.md#natural-language-processing) introduces how to identify the text and target needed for a genuine language task.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect the sampling contract before a speech model](#lesson-20-7-part-1) · [2. Work it out · Calculate audio duration from a sample count and a sampling rate](#lesson-20-7-part-2) · [3. Model and app · Which two properties should you verify before interpreting a speech signal?](#lesson-20-7-part-3) · [Practice and answers](#lesson-20-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 9 of 10 in this chapter**
> 📍 Course step 359 of 579 · Current lesson 20.7
>
> **[Next → 20.8 Choose a library by its task and artifact contract](../08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)**
>
> [← Previous · 20.6.1 Keep documents disjoint and align subwords to characters](../06-evaluation/01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-7)

<!-- learning-navigation: end 20.7 top -->

</details>

<a id="lesson-20-7-part-1"></a>

<p class="lesson-band"><strong>Topic 20.7 / Steps 1–3 · Inspect the sampling contract before a speech model</strong></p>

<a id="lesson-20-7-step-1"></a>

## 1. Introduction: build intuition

A recording has 16,000 samples at 8,000 samples per second. How many samples represent a tenth of a second?

A phone call record gives no sampling rate or waveform.

<a id="lesson-20-7-step-2"></a>

## 2. What it is and why it matters

At 16,000 samples per second, 0.1 seconds contains 1,600 samples. A 440 Hz tone completes forty-four cycles in that interval. The Nyquist limit is half the sample rate; frequencies above it can alias without suitable filtering/resampling. A sample rate is part of the audio schema, not a plotting detail.

A waveform records amplitude over time. A Fourier spectrum describes frequency content over a window. A spectrogram repeats that calculation in local time windows. Mel bands combine frequencies on a perceptual scale, and MFCCs summarize a log-mel representation. Frame size, hop, window function and normalization affect the features. Preserve channel and amplitude conventions.

Whisper/wav2vec-style systems perform speech recognition, text-to-speech systems synthesize audio and audio classifiers predict clip labels. Accent/language/noise, consent and recording conditions affect evaluation. librosa and torchaudio offer processing tools but this CPU fixture uses NumPy only and creates a synthetic tone with no human recording or model download. Chapter 37 develops the full speech/audio track.

**In the shared project.** Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

<a id="lesson-20-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Check sample rate, channels and duration before using speech features or comparing audio clips.

<a id="lesson-20-7-part-2"></a>

<p class="lesson-band"><strong>Topic 20.7 / Steps 4–5 · Work it out · Calculate audio duration from a sample count and a sampling rate</strong></p>

<a id="lesson-20-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Input query — 440. Fitting and representation — Inspect the sampling contract before a speech model. Checked result — 440.0 8000.0.](../../assets/figures/20-natural-language-processing-nlp/07-speech-and-audio/figures/20-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-20-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A recording has 16,000 samples at 8,000 samples per second. Use this case to calculate audio duration from a sample count and a sampling rate.

**Worked reasoning.** Divide sample count by sample rate to get two seconds. A channel label alone contains neither measurement.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 20.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>440</code> |
| Line 3 · <code>sample_rate</code> | <code>16000</code> |
| Line 8 · <code>peak</code> | <code>440</code> |
| Terminal · final line | <code>440.0 8000.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-7.py) contains

```python
import numpy as np
query = 440
sample_rate=16000
time=np.arange(1600)/sample_rate
wave=np.sin(2*np.pi*query*time)
spectrum=np.abs(np.fft.rfft(wave))
frequencies=np.fft.rfftfreq(len(wave),1/sample_rate)
peak=float(frequencies[np.argmax(spectrum)])
print(len(wave),len(wave)/sample_rate)
print(peak,sample_rate/2)
assert 0<query<sample_rate/2 and abs(peak-query)<=10
```

Run

```text
python 20-natural-language-processing-nlp/07-speech-and-audio/examples/20-7.py
```

Expected output

```text
1600 0.1
440.0 8000.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The peak is measured in hertz and limited by finite-window resolution. The synthetic FFT check establishes a representation contract, not recognition quality. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-20-7-part-3"></a>

<p class="lesson-band"><strong>Topic 20.7 / Steps 6–7 · Model and app · Which two properties should you verify before interpreting a speech signal?</strong></p>

<a id="lesson-20-7-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A phone call record gives no sampling rate or waveform. Verify both before attempting to turn a recording into model inputs.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Verify both before attempting to turn a recording into model inputs.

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

<a id="quiz-20-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 880`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-7.md) · [Fresh retry](practice/20-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-20-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A phone call record gives no sampling rate or waveform. Verify both before attempting to turn a recording into model inputs.

**Check your understanding.** Which two properties should you verify before interpreting a speech signal?

**Try it.** An audio clip has 8,000 samples. Can you infer its duration from that count alone?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-20-7)

**You’re ready to continue when you can calculate audio duration from a sample count and a sampling rate** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.8 · NLP Libraries](../08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract). There you will identify the text-processing artifacts that must accompany a trained model.

<!-- learning-navigation: start 20.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 9 of 10 in this chapter**
> 📍 Course step 359 of 579 · Current lesson 20.7
>
> **[Next → 20.8 Choose a library by its task and artifact contract](../08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)**
>
> [← Previous · 20.6.1 Keep documents disjoint and align subwords to characters](../06-evaluation/01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-7)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/07-speech-and-audio/figures/20-7.png)

<!-- learning-navigation: end 20.7 bottom -->
