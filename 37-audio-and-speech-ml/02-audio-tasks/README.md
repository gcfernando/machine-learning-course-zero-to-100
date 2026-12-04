<!-- node-id: 37.2; role: topic -->
# Match the audio task to its outputs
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

[Chapter](../README.md) · [Home](../../README.md)

Does the system need a class,a transcript,a speaker or a waveform? Audio classification assigns a category. Speech recognition transcribes words. Speaker recognition compares identity representations and needs appropriate privacy,consent and group evaluation. Text-to-speech generates speech from text. Audio embeddings support retrieval,while audio-language models combine modalities and generation creates new waveforms.

Metrics must match the task and input conditions. Class accuracy says nothing about transcription quality. A tone-frequency classifier is a transparent CPU baseline for our synthetic task;it has no speech recognition capability. Test background noise,resampling and grouped recording splits before claiming broader performance. Generative outputs need separate intelligibility,naturalness,safety and provenance evidence.

![Synthetic tone200Hz. FFT dominant frequency200. Threshold300Hz. Class low.](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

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

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-37-2"></a>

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
