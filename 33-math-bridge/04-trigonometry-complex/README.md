<!-- node-id: 33.4; role: topic -->
# Use angles and complex coordinates
<!-- learning-navigation: start 33.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 10 of 13 in this chapter**
> 📍 Course step 513 of 579 · Current lesson 33.4
>
> **[Next → 33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)**
>
> [← Previous · 33.3.1 Read symbols and expand compact expressions](../03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-4)

<!-- learning-navigation: end 33.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Where does a point lie on a rotating unit circle? A full turn measures2pi radians. At angle zero,the point is[1,0];at pi/2 it is[0,1]. Cosine supplies the horizontal coordinate and sine the vertical one. A radian measures arc length divided by radius,so the unit-circle arc length equals its angle.

A complex number a+bj stores a real coordinate a and imaginary coordinate b,with j squared equal to minus one. Its magnitude is the distance from zero;its argument is the angle. Multiplying by j turns a point by pi/2. Complex exponentials combine rotation and amplitude,a foundation for Fourier analysis. Begin with the coordinate picture before compact signal notation.

![Full turn2pi radians. Quarter turnpi/2. Complex exp(j*pi/2). Coordinates[0,1],magnitude1.](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.4.py), or save the following complete code at that path. Run `python 33-math-bridge/04-trigonometry-complex/examples/33.4.py`.

```python
import math,cmath
angle = math.pi/2
point = cmath.exp(1j*angle)
print(round(point.real,6),round(point.imag,6),round(abs(point),6))
z = 3+4j
print(abs(z), z*1j)
```

Expected output

```text
0.0 1.0 1.0
5.0 (-4+3j)
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-33-4"></a>

## Practical quiz

> [!TIP]
> Use angle pi. Report real/imaginary coordinates and magnitude. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.4.md) · [Fresh retry](practice/33.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md)
<!-- learning-navigation: start 33.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 10 of 13 in this chapter**
> 📍 Course step 513 of 579 · Current lesson 33.4
>
> **[Next → 33.4.1 Read amplitude,frequency and phase](01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)**
>
> [← Previous · 33.3.1 Read symbols and expand compact expressions](../03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-4)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/04-trigonometry-complex/figures/33.4.png)

<!-- learning-navigation: end 33.4 bottom -->
