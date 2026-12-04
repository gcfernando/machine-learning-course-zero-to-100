<!-- node-id: 33.4.1; role: section -->
# Read amplitude,frequency and phase
<!-- learning-navigation: start 33.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 11 of 13 in this chapter**
> 📍 Course step 514 of 579 · Current lesson 33.4.1
>
> **[Next → 33.5 Check the logic behind a claim](../05-reasoning-proof/README.md#check-the-logic-behind-a-claim)**
>
> [← Previous · 33.4 Use angles and complex coordinates](README.md#use-angles-and-complex-coordinates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-4-1)

<!-- learning-navigation: end 33.4.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

How often does a signal repeat? Define y(t)=2sin(2pi t),with t in seconds. Its amplitude is2 signal units,frequency1cycle/second and period1second. At t=0,.25,.5,.75,1 it has values0,2,0,-2,0. A phase shift moves the cycle without changing amplitude or frequency. A cosine is a sine shifted by pi/2.

For general A sin(2pi f t+phase),A scales amplitude,f counts cycles per second and phase is an angle in radians. A complex exponential exp(j*angle) has cosine and sine as its real/imaginary parts. Sampling only once per cycle can hide the oscillation. The next audio chapter introduces sampling constraints and Fourier decomposition.

![Amplitude2units. Frequency1Hz. Samples0,2,0,-2,0. Period1second.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.4.1.py), or save the following complete code at that path. Run `python 33-math-bridge/04-trigonometry-complex/examples/33.4.1.py`.

```python
import math
amplitude,frequency,phase = 2.,1.,0.
times = [0.,.25,.5,.75,1.]
values = [amplitude*math.sin(2*math.pi*frequency*t+phase) for t in times]
print([round(value,6) for value in values])
print("period seconds",1/frequency)
```

Expected output

```text
[0.0, 2.0, 0.0, -2.0, -0.0]
period seconds 1.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-33-4-1"></a>

## Practical quiz

> [!TIP]
> Use amplitude3 with unchanged frequency and phase. Report the five samples and period. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.4.1.md) · [Fresh retry](practice/33.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

![A sine wave from0to1second,with samples0,2,0,-2,0at quarter-second intervals.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/signal.png)

Look first at the two-unit peak at.25seconds. One full cycle takes one second.
<!-- learning-navigation: start 33.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 11 of 13 in this chapter**
> 📍 Course step 514 of 579 · Current lesson 33.4.1
>
> **[Next → 33.5 Check the logic behind a claim](../05-reasoning-proof/README.md#check-the-logic-behind-a-claim)**
>
> [← Previous · 33.4 Use angles and complex coordinates](README.md#use-angles-and-complex-coordinates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-4-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.1.png)

<!-- learning-navigation: end 33.4.1 bottom -->
