<!-- node-id: 21.3.1; role: section -->
# Classify a small image before scaling architectures
<!-- learning-navigation: start 21.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 6 of 14 in this chapter**
> 📍 Course step 366 of 579 · Current lesson 21.3.1
>
> **[Next → 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)**
>
> [← Previous · 21.3 Choose outputs for the vision question](README.md#choose-outputs-for-the-vision-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-1)

<!-- learning-navigation: end 21.3.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What label should one image receive? A transparent bright/dark classifier compares mean pixel intensity with a declared threshold. It is a baseline for our synthetic task,with no learned invariance. A CNN learns spatial filters; ViT uses patch tokens and attention; Swin uses shifted local windows; ConvNeXt modernizes convolutional blocks. Their suitability depends on data,budget and evaluation.

Transfer from ImageNet or self-supervised backbones requires the associated preprocessing,label mapping and license. Freeze a head or fine-tune only on permitted fitting data. Compare a declared baseline,report slices such as lighting,and retain group-separated final scenes.

![Mean pixel intensity. Threshold127. All black ->class0. All white ->class1.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.1.py`.

```python
import numpy as np
images = [np.zeros((2,2)),np.full((2,2),255)]
threshold = 127
for image in images:
    print(float(image.mean()),int(image.mean()>threshold))
```

Expected output

```text
0.0 0
255.0 1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3-1"></a>

## Practical quiz

> [!TIP]
> Classify image[[0,255],[0,255]] at threshold127. What happens if threshold becomes128? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.1.md) · [Fresh retry](practice/21.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 6 of 14 in this chapter**
> 📍 Course step 366 of 579 · Current lesson 21.3.1
>
> **[Next → 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)**
>
> [← Previous · 21.3 Choose outputs for the vision question](README.md#choose-outputs-for-the-vision-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.1.png)

<!-- learning-navigation: end 21.3.1 bottom -->
