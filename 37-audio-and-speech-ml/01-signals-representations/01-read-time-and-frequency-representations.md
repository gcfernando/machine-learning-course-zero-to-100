<!-- node-id: 37.1.1; role: section -->
# Read time and frequency representations

**By the end of this unit, you can locate a tone on a spectrogram using the sample rate and frame length.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [37 Audio and Speech ML](../README.md#audio-and-speech-machine-learning) → [37.1 Audio Signals and Representations](README.md#sample-a-waveform-with-units-and-an-identity) → 37.1.1 From Waveform to Spectrogram

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [37.1 · Audio Signals and Representations](README.md#sample-a-waveform-with-units-and-an-identity) introduces how to convert between sample count, sample rate and recording duration.

**Before you start.** A waveform is a sequence of measured amplitudes. Sample rate counts those measurements per second. Frequency counts cycles per second, measured in hertz. [Revisit 33.4.1 · Read a Periodic Signal](../../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase).

<!-- unit-reading-map -->

**In this unit**

[1. Read time and frequency representations](#lesson-37-1-1-part-1) · [2. Locate a known tone on the frequency axis](#lesson-37-1-1-part-2) · [3. Trace a recording and a contact record to their respective models](#lesson-37-1-1-part-3) · [Practice and answers](#lesson-37-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 37.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 3 of 5 in this chapter**
> 📍 Course step 546 of 579 · Current lesson 37.1.1
>
> **[Next → 37.2 Match the audio task to its outputs](../02-audio-tasks/README.md#match-the-audio-task-to-its-outputs)**
>
> [← Previous · 37.1 Sample a waveform with units and an identity](README.md#sample-a-waveform-with-units-and-an-identity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-37-1-1)

<!-- learning-navigation: end 37.1.1 top -->

</details>

<a id="lesson-37-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 37.1.1 / Steps 1–3 · Read time and frequency representations</strong></p>

<a id="lesson-37-1-1-step-1"></a>

## 1. Introduction: build intuition

Hum a steady note, then hum a higher one. On a graph of air pressure against time, both wiggle up and down. A spectrogram gives you another view. It shows when each pitch is present. By the end you can locate a 200-hertz tone on that graph and explain which measurements the call table lacks.

<a id="lesson-37-1-1-step-2"></a>

## 2. What it is and why it matters

A microphone measures changes in pressure. The ordered measurements form a *waveform*. A sampling rate of 2,000 hertz (Hz) means 2,000 measurements per second. The interval between two samples is 1/2,000 second, or 0.5 milliseconds. A pure 200 Hz tone repeats once every 1/200 second, so the recorder captures ten measurements per cycle.

To see whether the pitch changes, cut the waveform into short overlapping pieces called *frames*. A short-time Fourier transform (STFT) measures the strength of different frequencies in each frame. In a spectrogram, read time from left to right and frequency from bottom to top. A steady tone makes a horizontal band. The Hann window used here tapers each frame at the edges, spreading some energy over neighboring frequency bins.

**In the shared project.** A waveform is a sequence of measured amplitudes. A sampling rate gives the number of measurements per second. A transcript records speech as text. A duration alone contains none of those amplitudes or words.

<a id="lesson-37-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use signal calculations on actual samples with a known rate. A channel name or total duration cannot recover the sound.

Use a waveform to locate the instant a sound begins. Use a spectrogram to see whether its pitch changes. A longer frame can distinguish closer frequencies, at the cost of averaging over a longer interval. The pre-call table records the dates of contact opportunities. It cannot answer either sound question.

<a id="lesson-37-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 37.1.1 / Steps 4–5 · Locate a known tone on the frequency axis</strong></p>

<a id="lesson-37-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Read the dates in the first two rows. Seven days separate two *events*. An audio sampling interval measures the time between two microphone readings within one recording. None of these rows contains a microphone reading.

**Miniature example.** The figure uses a synthetic one-second tone, generated with a sine function. At 2,000 samples per second, each 200-sample frame spans 0.1 second. Moving ahead 100 samples starts the next frame 0.05 second later.

![The waveform repeats ten times in 0.05 seconds. The power spectrogram has a horizontal band at 200 Hz across all 19 time frames.](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png)

Start with the two upper panels. The left shows ten cycles in 0.05 seconds, giving 10/0.05 = 200 cycles per second. The right shows the same pitch as a horizontal band, one column per time frame. The lower panels summarize frequency bands into fewer numbers for downstream models. [Reproduce the figure](../evidence/audio_lab.py) · [See the frame and bin calculation](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.1.png)

<a id="lesson-37-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At 2,000 samples per second with 200 samples per frame, frequency bins are ten hertz apart. Use this case to locate a tone on a spectrogram using the sample rate and frame length.

**Worked reasoning.** A 200 Hz tone lies at bin 20 when the window covers an integer number of cycles.

**Manual calculation.** Number the samples from 0 to 1,999. A whole frame can start at 0, 100, 200, and so on through 1,800. That makes (2,000 − 200)/100 + 1 = 19 frames. A real-valued 200-sample frame has 200/2 + 1 = 101 nonnegative frequency bins, including zero and 1,000 Hz. Neighboring bins are 2,000/200 = 10 Hz apart. The tone falls at bin 200/10 = 20, counting from zero.

The program below uses only complete frames. Padding the boundary with extra samples changes the number of frames. A signal shorter than one frame needs an explicit policy before you compare shapes.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/37.1.1.py), or save the following complete code at that path. Run `python 37-audio-and-speech-ml/01-signals-representations/examples/37.1.1.py`.

```python
import numpy as np
from scipy.signal import stft
sample_rate = 2000
time = np.arange(2000)/sample_rate
wave = np.sin(2*np.pi*200*time)
freq,frames,spectrum = stft(wave,fs=sample_rate,nperseg=200,noverlap=100,boundary=None,padded=False)
dominant = freq[np.argmax(np.abs(spectrum).mean(axis=1))]
print(dominant,spectrum.shape)
assert abs(dominant-200)<1e-10
```

Expected output

```text
200.0 (101, 19)
```

The first printed value, 200.0, is the frequency in hertz with the greatest average magnitude. The pair (101, 19) gives the measured array shape. Changing the pure tone while keeping the rate, duration and frame settings fixed moves the strongest bin and preserves the shape.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 37.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>sample_rate</code> | <code>2000</code> |
| Line 7 · <code>dominant</code> | <code>200</code> |
| Terminal · final line | <code>200.0 (101, 19)</code> |

</details>

<a id="lesson-37-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 37.1.1 / Steps 6–7 · Trace a recording and a contact record to their respective models</strong></p>

<a id="lesson-37-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

In the [audio laboratory](../evidence/audio_lab.py) a miniature classifier learns to distinguish two synthetic tones. Recordings generated in the same source group stay together when the lab separates training and evaluation. The [recorded run](../evidence/audio-lab-report.json) used eight training recordings and classified four of four held-out recordings correctly. Four synthetic tones give little information about performance on speech.

The shared subscription model receives a contact count and a channel. Neither is an audio sample. Its saved preprocessing and coefficients use the existing tabular inputs. [Training and evaluation](../../projects/pre-call/evaluate.py) · [saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-37-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The client sends a count and a channel. The value `phone` describes the planned channel. Sending an extra field named `waveform` fails the backend’s exact-field check. The valid example below follows the tabular route from the form through validation, saved preprocessing and scoring, back to a displayed probability.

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

<a id="quiz-37-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use tone300Hz with the same window and sample rate. Predict dominant frequency and number of frames. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/37.1.1.md) · [Fresh retry](practice/37.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Run the synthetic representation and grouped-classification lab](../evidence/audio_lab.py). From the course root run `python 37-audio-and-speech-ml/evidence/audio_lab.py`;inspect its [report](../evidence/audio-lab-report.json) and [figure](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png).

<a id="lesson-37-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Time and frequency representations need a sampling interval. A UTC timestamp identifies when an event occurred and cannot provide that interval.

**Check your understanding.** What role does a sampling interval play in a frequency representation?

**Try it.** If a 300 Hz tone is sampled at 2,000 Hz using the same 200-sample frames and 100-sample hop, which bin is strongest and how many frames remain?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-37-1-1)

**You’re ready to continue when you can locate a tone on a spectrogram using the sample rate and frame length** on the closing exercise and explain how you checked your answer.

**Next unit.** [37.2 · Audio and Speech Tasks](../02-audio-tasks/README.md#match-the-audio-task-to-its-outputs). There you will choose a speech or audio target that answers the user’s actual question.

<!-- learning-navigation: start 37.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 3 of 5 in this chapter**
> 📍 Course step 546 of 579 · Current lesson 37.1.1
>
> **[Next → 37.2 Match the audio task to its outputs](../02-audio-tasks/README.md#match-the-audio-task-to-its-outputs)**
>
> [← Previous · 37.1 Sample a waveform with units and an identity](README.md#sample-a-waveform-with-units-and-an-identity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-37-1-1)
> 🔎 [Open full-size figure](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.1.png)

<!-- learning-navigation: end 37.1.1 bottom -->
