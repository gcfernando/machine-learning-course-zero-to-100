<!-- node-id: 37.2; role: topic -->
# Match the audio task to its outputs

**By the end of this unit, you can choose a speech or audio target that answers the user’s actual question.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [37 Audio and Speech ML](../README.md#audio-and-speech-machine-learning) → 37.2 Audio and Speech Tasks

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 37.2.1 | Section | [Classify grouped recordings and score a transcript](01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [37 · Audio and Speech ML](../README.md#audio-and-speech-machine-learning) introduces how to distinguish call metadata from an audio signal.

**Before you start.** A waveform is a sequence of measured amplitudes. Sample rate counts those measurements per second. Frequency counts cycles per second, measured in hertz. [Revisit 33.4.1 · Read a Periodic Signal](../../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase).

<!-- unit-reading-map -->

**In this unit**

[1. Match the audio task to its outputs](#lesson-37-2-part-1) · [2. Work it out · Choose a speech or audio target that answers the user’s actual question](#lesson-37-2-part-2) · [3. Model and app · Which output contract would distinguish transcription from classification?](#lesson-37-2-part-3) · [Practice and answers](#lesson-37-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 37.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 4 of 5 in this chapter**
> 📍 Course step 547 of 579 · Current lesson 37.2
>
> **[Next → 37.2.1 Classify grouped recordings and score a transcript](01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)**
>
> [← Previous · 37.1.1 Read time and frequency representations](../01-signals-representations/01-read-time-and-frequency-representations.md#read-time-and-frequency-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-37-2)

<!-- learning-navigation: end 37.2 top -->

</details>

<a id="lesson-37-2-part-1"></a>

<p class="lesson-band"><strong>Topic 37.2 / Steps 1–3 · Match the audio task to its outputs</strong></p>

<a id="lesson-37-2-step-1"></a>

## 1. Introduction: build intuition

A low-versus-high tone label cannot tell someone which words were spoken. Does the system need a class,a transcript,a speaker or a waveform?

Decide whether the output should be a transcript, a class or a timestamped event.

<a id="lesson-37-2-step-2"></a>

## 2. What it is and why it matters

Audio classification assigns a category. Speech recognition transcribes words. Speaker recognition compares identity representations and needs appropriate privacy,consent and group evaluation. Text-to-speech generates speech from text. Audio embeddings support retrieval,while audio-language models combine modalities and generation creates new waveforms.

Metrics must match the task and input conditions. Class accuracy says nothing about transcription quality. A tone-frequency classifier is a transparent CPU baseline for our synthetic task;it has no speech recognition capability. Test background noise,resampling and grouped recording splits before claiming broader performance. Generative outputs need separate intelligibility,naturalness,safety and provenance evidence.

**In the shared project.** A waveform is a sequence of measured amplitudes. A sampling rate gives the number of measurements per second. A transcript records speech as text. A duration alone contains none of those amplitudes or words.

<a id="lesson-37-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use signal calculations on actual samples with a known rate. A channel name or total duration cannot recover the sound.

Define whether a user needs a sound class, transcript or timestamp before choosing audio labels and metrics.

<a id="lesson-37-2-part-2"></a>

<p class="lesson-band"><strong>Topic 37.2 / Steps 4–5 · Work it out · Choose a speech or audio target that answers the user’s actual question</strong></p>

<a id="lesson-37-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Synthetic tone200Hz. FFT dominant frequency200. Threshold300Hz. Class low.](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-37-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A low-versus-high tone label cannot tell someone which words were spoken. Use this case to choose a speech or audio target that answers the user’s actual question.

**Worked reasoning.** A transcript requires reference words and a system trained to produce words.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 37.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>rate</code> | <code>2000</code> |
| Terminal · final line | <code>400.0 high</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/37.2.py), or save the following complete code at that path. Run `python 37-audio-and-speech-ml/02-audio-tasks/examples/37.2.py`.

```python
import numpy as np
rate = 2000
time = np.arange(rate)/rate
for frequency in [200,400]:
    wave = np.sin(2*np.pi*frequency*time)
    bins = np.fft.rfftfreq(len(wave),1/rate)
    peak = bins[np.argmax(abs(np.fft.rfft(wave)))]
    print(peak,"high" if peak>300 else "low")
```

Expected output

```text
200.0 low
400.0 high
```

**Read the result.** The two known synthetic frequencies are assigned low and high classes. A class label suits this task. A transcript would require a sequence of words and a different reference answer.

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

<a id="lesson-37-2-part-3"></a>

<p class="lesson-band"><strong>Topic 37.2 / Steps 6–7 · Model and app · Which output contract would distinguish transcription from classification?</strong></p>

<a id="lesson-37-2-step-6"></a>

## 6. Show how to apply the concept to a model

Decide whether the output should be a transcript, a class or a timestamped event. The call app currently returns a probability and a decision.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-37-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call app currently returns a probability and a decision.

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

<a id="quiz-37-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use frequency250Hz. State peak and class. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/37.2.md) · [Fresh retry](practice/37.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [37.2.1 Classify grouped recordings and score a transcript](01-classify-grouped-recordings-and-score-a-transcript.md)

[Run the synthetic representation and grouped-classification lab](../evidence/audio_lab.py). From the course root run `python 37-audio-and-speech-ml/evidence/audio_lab.py`;inspect its [report](../evidence/audio-lab-report.json) and [figure](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png).

<a id="lesson-37-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Decide whether the output should be a transcript, a class or a timestamped event. The call app currently returns a probability and a decision.

**Check your understanding.** Which output contract would distinguish transcription from classification?

**Try it.** A caller asks what words were spoken, while a miniature model returns low or high tone. What mismatch should you identify?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-37-2)

**You’re ready to continue when you can choose a speech or audio target that answers the user’s actual question** on the closing exercise and explain how you checked your answer.

**Next unit.** [37.2.1 · Classify, Transcribe and Evaluate](01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript). There you will calculate a word error rate and keep related recordings together in evaluation.

<!-- learning-navigation: start 37.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 4 of 5 in this chapter**
> 📍 Course step 547 of 579 · Current lesson 37.2
>
> **[Next → 37.2.1 Classify grouped recordings and score a transcript](01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)**
>
> [← Previous · 37.1.1 Read time and frequency representations](../01-signals-representations/01-read-time-and-frequency-representations.md#read-time-and-frequency-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-37-2)
> 🔎 [Open full-size figure](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.png)

<!-- learning-navigation: end 37.2 bottom -->
