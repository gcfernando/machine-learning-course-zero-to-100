<!-- node-id: 37; role: chapter -->
# Audio and speech machine learning

**By the end of this unit, you can distinguish call metadata from an audio signal.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 37.1 | Topic | [Sample a waveform with units and an identity](01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity) |
| 37.2 | Topic | [Match the audio task to its outputs](02-audio-tasks/README.md#match-the-audio-task-to-its-outputs) |

[Companion files, figures and worked solutions](../docs/companion-files/37.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A waveform is a sequence of measured amplitudes. Sample rate counts those measurements per second. Frequency counts cycles per second, measured in hertz. [Revisit 33.4.1 · Read a Periodic Signal](../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase).

<!-- unit-reading-map -->

**In this unit**

[1. Audio and speech machine learning](#lesson-37-part-1) · [2. Work it out · Distinguish call metadata from an audio signal](#lesson-37-part-2) · [3. Model and app · What observations would turn a phone contact record into a speech example?](#lesson-37-part-3) · [Practice and answers](#lesson-37-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 37 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 1 of 5 in this chapter**
> 📍 Course step 544 of 579 · Current chapter overview 37
>
> **[Next → 37.1 Sample a waveform with units and an identity](01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity)**
>
> [← Previous · 36.3.1 Separate Relevance, Index Recall and Downstream Quality](../36-search-and-information-retrieval/03-retrieval-evaluation/01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 37 top -->

</details>

<a id="lesson-37-part-1"></a>

<p class="lesson-band"><strong>Chapter 37 / Steps 1–3 · Audio and speech machine learning</strong></p>

<a id="lesson-37-step-1"></a>

## 1. Introduction: build intuition

A record says a phone contact lasted twenty seconds. Could you play it back, count its samples or transcribe a word?

A row records phone as the planned channel. Can you count 200 cycles per second from that row?

<a id="lesson-37-step-2"></a>

## 2. What it is and why it matters

A waveform is a sequence of measured amplitudes. A sampling rate gives the number of measurements per second. A transcript records speech as text. A duration alone contains none of those amplitudes or words.

**Chapter guide and learning sequence**

> [!NOTE]
> What does an audio model receive,and what can its result establish? Begin with [periodic signals](../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md),arrays and [group/time evaluation](../09-data-splitting-validation-strategy-and-data-leakage/README.md). Default examples use original synthetic tones on CPU. Install the pinned review environment for the full lab.

1. [Audio signals and representations](01-signals-representations/README.md)
2. [Audio tasks and evaluation](02-audio-tasks/README.md)

Four instructional units include explanations,diagrams,code,practical tasks,keys and retries. Run `python 37-audio-and-speech-ml/evidence/audio_lab.py` to generate waveform/STFT/log-mel/MFCC comparisons,fit a grouped synthetic-tone classifier,check a noisy background condition and verify polyphase resampling. Study estimate is two to four hours. At the checkpoint,explain an aliasing pair,label time/frequency axes,verify source-group separation and align a changed transcript before computing WER. Repeat the fresh cases tomorrow.

[Representation figure](../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png) · [Observed lab report](evidence/audio-lab-report.json) · [Sources](sources.md) · [Review](review.md) · [Home](../README.md)

## Advanced application evidence

[An actual offline recognizer decodes a permitted upstream speech fixture andshows errors underfixed noise/resampling conditions withword alignments.](offline-recognition-lab.md) The companion records exact dependencies,commands,outputs,practical tasks andremaining limits.

<a id="lesson-37-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use signal calculations on actual samples with a known rate. A channel name or total duration cannot recover the sound.

Use audio models when sampled sound is available. A call record containing only a channel and duration supports tabular analysis.

A call record says phone.

Use the worked miniature below when you need the technique's original input type. In the shared application, first check whether the required measurements exist.

<a id="lesson-37-part-2"></a>

<p class="lesson-band"><strong>Chapter 37 / Steps 4–5 · Work it out · Distinguish call metadata from an audio signal</strong></p>

<a id="lesson-37-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-37-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two recordings can have the same duration but different pitches. Use this case to distinguish call metadata from an audio signal.

**Worked reasoning.** Duration and a phone label do not supply the waveform needed to measure a frequency.

**Work it through on paper.** No audio samples accompany the category. A synthetic tone sampled at 2,000 measurements per second provides ten measurements per cycle for a 200 Hz tone. The audio miniature supplies the missing type of evidence.

**Manual calculation or check.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../projects/pre-call/course_cases.py)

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

<a id="lesson-37-part-3"></a>

<p class="lesson-band"><strong>Chapter 37 / Steps 6–7 · Model and app · What observations would turn a phone contact record into a speech example?</strong></p>

<a id="lesson-37-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A call record says phone. To study speech you would also need the recording, its sampling rate and permission to use it.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-37-step-7"></a>

## 7. Show the complete client-application-to-model flow

To study speech you would also need the recording, its sampling rate and permission to use it.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-37-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A call record says phone. To study speech you would also need the recording, its sampling rate and permission to use it.

**Check your understanding.** What observations would turn a phone contact record into a speech example?

**Try it.** A record says phone and duration 20 seconds. Can you compute the dominant vocal frequency from those two fields?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-37)

**You’re ready to continue when you can distinguish call metadata from an audio signal** on the closing exercise and explain how you checked your answer.

**Next unit.** [37.1 · Audio Signals and Representations](01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity). There you will convert between sample count, sample rate and recording duration.

<!-- learning-navigation: start 37 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 1 of 5 in this chapter**
> 📍 Course step 544 of 579 · Current chapter overview 37
>
> **[Next → 37.1 Sample a waveform with units and an identity](01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity)**
>
> [← Previous · 36.3.1 Separate Relevance, Index Recall and Downstream Quality](../36-search-and-information-retrieval/03-retrieval-evaluation/01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 37 bottom -->
