# Chapter37 sources

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Opened2026-12-03. All tones,recording groups,transcript strings,diagrams and code are original. Python3.12.10,NumPy2.2.3,SciPy1.15.1 and scikit-learn1.6.1 ran on Windows CPU. Synthetic recording groups carry no speaker identity or personal audio.

- [SciPy1.15.1 STFT](https://docs.scipy.org/doc/scipy-1.15.1/reference/generated/scipy.signal.stft.html). 37.1.1. Sampling frequency,window,overlap and returned time/frequency dimensions. This versioned API is marked legacy;the source identifies ShortTimeFFT as a newer alternative.
- [Hugging Face Evaluate WER card](https://huggingface.co/spaces/evaluate-metric/wer/blob/main/README.md). 37.2.1. Edit alignment,substitution/deletion/insertion denominator and normalization context.
- [Python3.12 complex math](https://docs.python.org/3.12/library/cmath.html). 37.1 andthe33.4prerequisite. Complex rotation context for Fourier representation.

The attempted librosa MFCC and mel-filter documentation pages were unavailable. The lab therefore implements and declares its own eight triangular bands on the HTK-style mel formula and an orthonormal type-II cosine transform rather than claiming exact parity with librosa defaults. The transcript evaluation is a text fixture,not an ASR execution.
