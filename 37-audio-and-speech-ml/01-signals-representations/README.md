<!-- node-id: 37.1; role: topic -->
# Sample a waveform with units and an identity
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

[Chapter](../README.md) · [Home](../../README.md)

What numbers enter an audio model? A waveform stores amplitude samples measured at a sampling rate. With8samples/second,a1Hz sine has eight samples per cycle. Duration equals sample count divided by sampling rate. Frequency is cycles per second,while amplitude controls the sample magnitude. A digital value is not a calibrated sound-pressure level unless the recording chain establishes that meaning.

Sampling below the needed rate can alias distinct signals into identical samples. At8Hz,a7Hz sine aliases to a negative1Hz sine. Resampling requires filtering to prevent high-frequency energy folding into the new band. Preserve source recording/speaker identities so derived clips do not cross evaluation boundaries.

![8samples/second. 1Hz synthetic sine. 8samples in1second. 7Hz aliases to negative1Hz.](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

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

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Spectrograms.** A spectrogram displays signal energy by time and frequency. A sustained tone produces energy near one frequency across several windows. A short pulse can spread energy across frequencies while occupying few time windows.

<a id="quiz-37-1"></a>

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
