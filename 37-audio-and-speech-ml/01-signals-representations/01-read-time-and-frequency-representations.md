<!-- node-id: 37.1.1; role: section -->
# Read time and frequency representations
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

[Chapter](../README.md) · [Home](../../README.md)

Where does a tone appear in a spectrogram? A1second200Hz sine sampled at2000Hz repeats200times. A Fourier transform compares the waveform with frequency components. A short-time transform applies a window to overlapping frames so changes can be located in time. The Hann window reduces boundary discontinuities at the expense of spreading a tone across neighboring bins.

The code prints the dominant frequency and STFT dimensions. Frequency resolution depends on window duration;time resolution depends on frame hop and window. A mel representation pools spectral power through a perceptual frequency scale,then often logs energies. MFCC applies a cosine transform to log-mel energies. These emphasize different information and can discard phase. The companion lab constructs small original triangular bands and plots all representations without a model download.

![Rate2000Hz;duration1sec. Tone200Hz. Window200samples;hop100. STFT101bins x19frames.](../../assets/figures/37-audio-and-speech-ml/01-signals-representations/figures/37.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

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

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-37-1-1"></a>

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
