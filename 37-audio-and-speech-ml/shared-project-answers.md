# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-37"></a>

## 37 · Audio and speech machine learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What observations would turn a phone contact record into a speech example? | A call record says phone. To study speech you would also need the recording, its sampling rate and permission to use it. |
| Practice | A record says phone and duration 20 seconds. Can you compute the dominant vocal frequency from those two fields? | No. The fields give a category and elapsed time. You need sampled amplitudes and a sampling rate to estimate frequency. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

[Return to the lesson](README.md#audio-and-speech-machine-learning)

<a id="answer-37-1"></a>

## 37.1 · Sample a waveform with units and an identity

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does the call duration let you reconstruct the sound pressure samples? | A waveform is an ordered series of pressure-related samples. Contact duration gives elapsed seconds but supplies none of the sample amplitudes. |
| Practice | A synthetic recording contains 2,000 equally spaced samples at 2,000 Hz. Find its duration and sampling interval. | Duration is 2,000/2,000 = 1 second. Adjacent samples are 1/2,000 second, or 0.5 milliseconds, apart. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-signals-representations/solutions/37.1.md).

[Return to the lesson](01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity)

<a id="answer-37-1-1"></a>

## 37.1.1 · Read time and frequency representations

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What role does a sampling interval play in a frequency representation? | The interval between samples gives a time unit for the frequency axis. Without it, a peak in cycles per sample cannot be converted to cycles per second (hertz). |
| Practice | If a 300 Hz tone is sampled at 2,000 Hz using the same 200-sample frames and 100-sample hop, which bin is strongest and how many frames remain? | The 10 Hz spacing places the peak at bin 30, counting from zero. The same 2,000 samples and unchanged frame length and hop still give 19 complete frames. |

**Interpretation.** Time and frequency representations need a sampling interval. A UTC timestamp identifies when an event occurred and cannot provide that interval.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-signals-representations/solutions/37.1.1.md).

[Return to the lesson](01-signals-representations/01-read-time-and-frequency-representations.md#read-time-and-frequency-representations)

<a id="answer-37-2"></a>

## 37.2 · Match the audio task to its outputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which output contract would distinguish transcription from classification? | Decide whether the output should be a transcript, a class or a timestamped event. The call app currently returns a probability and a decision. |
| Practice | A caller asks what words were spoken, while a miniature model returns low or high tone. What mismatch should you identify? | The model produces a sound class. Transcription requires a sequence of words with a reference transcript for evaluation. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-audio-tasks/solutions/37.2.md).

[Return to the lesson](02-audio-tasks/README.md#match-the-audio-task-to-its-outputs)

<a id="answer-37-2-1"></a>

## 37.2.1 · Classify grouped recordings and score a transcript

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which audio group corresponds to customer identity in the new-customer evaluation? | Keep one speaker's related recordings together if testing new-speaker generalization. Customer-group splitting demonstrates the corresponding boundary here. |
| Practice | One word is substituted in a four-word reference transcript. What is the word error rate, and how should related recordings be split for a classification check? | One edit divided by four reference words gives 25%. Keep recordings from the same source group on one side of the training/evaluation boundary. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-audio-tasks/solutions/37.2.1.md).

[Return to the lesson](02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)
