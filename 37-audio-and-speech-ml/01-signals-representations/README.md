<!-- node-id: 37.1; role: topic -->
# Sample a waveform with units and an identity

**By the end of this unit, you can convert between sample count, sample rate and recording duration.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [37 Audio and Speech ML](../README.md#audio-and-speech-machine-learning) → 37.1 Audio Signals and Representations

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 37.1.1 | Section | [Read time and frequency representations](01-read-time-and-frequency-representations.md#read-time-and-frequency-representations) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [37 · Audio and Speech ML](../README.md#audio-and-speech-machine-learning) introduces how to distinguish call metadata from an audio signal.

**Before you start.** A waveform is a sequence of measured amplitudes. Sample rate counts those measurements per second. Frequency counts cycles per second, measured in hertz. [Revisit 33.4.1 · Read a Periodic Signal](../../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase).

<!-- unit-reading-map -->

**In this unit**

[1. Sample a waveform with units and an identity](#lesson-37-1-part-1) · [2. Work it out · Convert between sample count, sample rate and recording duration](#lesson-37-1-part-2) · [3. Model and app · Does the call duration let you reconstruct the sound pressure samples?](#lesson-37-1-part-3) · [Practice and answers](#lesson-37-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 37.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 2 of 5 in this chapter**
> 📍 Course step 545 of 579 · Current lesson 37.1
>
> **[Next → 37.1.1 Read time and frequency representations](01-read-time-and-frequency-representations.md#read-time-and-frequency-representations)**
>
> [← Previous · 37 Audio and speech machine learning](../README.md#audio-and-speech-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-37-1)

<!-- learning-navigation: end 37.1 top -->

</details>

<a id="lesson-37-1-part-1"></a>

<p class="lesson-band"><strong>Topic 37.1 / Steps 1–3 · Sample a waveform with units and an identity</strong></p>

<a id="lesson-37-1-step-1"></a>

## 1. Introduction: build intuition

A signal sampled 1,000 times per second has one millisecond between samples. What numbers enter an audio model?

A waveform is an ordered series of pressure-related samples.

<a id="lesson-37-1-step-2"></a>

## 2. What it is and why it matters

A waveform stores amplitude samples measured at a sampling rate. With8samples/second,a1Hz sine has eight samples per cycle. Duration equals sample count divided by sampling rate. Frequency is cycles per second,while amplitude controls the sample magnitude. A digital value is not a calibrated sound-pressure level unless the recording chain establishes that meaning.

Sampling below the needed rate can alias distinct signals into identical samples. At8Hz,a7Hz sine aliases to a negative1Hz sine. Resampling requires filtering to prevent high-frequency energy folding into the new band. Preserve source recording/speaker identities so derived clips do not cross evaluation boundaries.

**In the shared project.** A waveform is a sequence of measured amplitudes. A sampling rate gives the number of measurements per second. A transcript records speech as text. A duration alone contains none of those amplitudes or words.

<a id="lesson-37-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use signal calculations on actual samples with a known rate. A channel name or total duration cannot recover the sound.

Preserve sample rate, amplitude convention and source identity before comparing recordings.

<a id="lesson-37-1-part-2"></a>

<p class="lesson-band"><strong>Topic 37.1 / Steps 4–5 · Work it out · Convert between sample count, sample rate and recording duration</strong></p>

<a id="lesson-37-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![8samples/second. 1Hz synthetic sine. 8samples in1second. 7Hz aliases to negative1Hz.](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-37-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A signal sampled 1,000 times per second has one millisecond between samples. Use this case to convert between sample count, sample rate and recording duration.

**Worked reasoning.** A thousand such samples represent one second of audio under the usual sample-count convention.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 37.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>sample_rate</code> | <code>8</code> |
| Line 3 · <code>seconds</code> | <code>[0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]</code> |
| Line 5 · <code>alias</code> | <code>[0, -0.707107, -1, -0.707107, 8.57253e-16, 0.707107, 1, 0.707107]</code> |
| Terminal · final line | <code>duration 1.0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/37.1.py), or save the following complete code at that path. Run `python 37-audio-and-speech-ml/01-signals-representations/examples/37.1.py`.

```python
import numpy as np
sample_rate = 8
seconds = np.arange(8)/sample_rate
wave = np.sin(2*np.pi*seconds)
alias = np.sin(2*np.pi*7*seconds)
print(np.round(wave,6).tolist())
print(bool(np.allclose(alias,-wave,atol=1e-12)))
print("duration",len(wave)/sample_rate)
```

Expected output

```text
[0.0, 0.707107, 1.0, 0.707107, 0.0, -0.707107, -1.0, -0.707107]
True
duration 1.0
```

**Read the result.** Eight evenly spaced samples cover one second in this fixture. The amplitude list supplies the shape. A duration field on its own supplies only the length of the interval.

**Spectrograms.** A spectrogram displays signal energy by time and frequency. A sustained tone produces energy near one frequency across several windows. A short pulse can spread energy across frequencies while occupying few time windows.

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

<a id="lesson-37-1-part-3"></a>

<p class="lesson-band"><strong>Topic 37.1 / Steps 6–7 · Model and app · Does the call duration let you reconstruct the sound pressure samples?</strong></p>

<a id="lesson-37-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A waveform is an ordered series of pressure-related samples. Contact duration gives elapsed seconds but supplies none of the sample amplitudes.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-37-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Contact duration gives elapsed seconds but supplies none of the sample amplitudes.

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

<a id="quiz-37-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use16samples at16Hz for1Hz. State duration and samples per cycle. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/37.1.md) · [Fresh retry](practice/37.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [37.1.1 Read time and frequency representations](01-read-time-and-frequency-representations.md)

[Run the synthetic representation and grouped-classification lab](../evidence/audio_lab.py). From the course root run `python 37-audio-and-speech-ml/evidence/audio_lab.py`;inspect its [report](../evidence/audio-lab-report.json) and [figure](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png).

<a id="lesson-37-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A waveform is an ordered series of pressure-related samples. Contact duration gives elapsed seconds but supplies none of the sample amplitudes.

**Check your understanding.** Does the call duration let you reconstruct the sound pressure samples?

**Try it.** A synthetic recording contains 2,000 equally spaced samples at 2,000 Hz. Find its duration and sampling interval.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-37-1)

**You’re ready to continue when you can convert between sample count, sample rate and recording duration** on the closing exercise and explain how you checked your answer.

**Next unit.** [37.1.1 · From Waveform to Spectrogram](01-read-time-and-frequency-representations.md#read-time-and-frequency-representations). There you will locate a tone on a spectrogram using the sample rate and frame length.

<!-- learning-navigation: start 37.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 2 of 5 in this chapter**
> 📍 Course step 545 of 579 · Current lesson 37.1
>
> **[Next → 37.1.1 Read time and frequency representations](01-read-time-and-frequency-representations.md#read-time-and-frequency-representations)**
>
> [← Previous · 37 Audio and speech machine learning](../README.md#audio-and-speech-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-37-1)
> 🔎 [Open full-size figure](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.png)

<!-- learning-navigation: end 37.1 bottom -->
