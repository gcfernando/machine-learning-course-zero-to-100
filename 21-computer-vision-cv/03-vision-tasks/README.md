<!-- node-id: 21.3; role: topic -->
# Choose outputs for the vision question
<!-- learning-navigation: start 21.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 5 of 14 in this chapter**
> 📍 Course step 365 of 579 · Current lesson 21.3
>
> **[Next → 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)**
>
> [← Previous · 21.2.1 Choose color only when its signal matters](../02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3)

<!-- learning-navigation: end 21.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Does the application need a category,a region or a mask? Classification assigns a label to an image. Detection locates objects with boxes. Segmentation labels pixels; instances distinguish separate objects of one category. Pose estimates landmark coordinates. The output contract determines annotation effort,evaluation and failure handling.

Start with a tiny geometric fixture and a transparent baseline. A thresholded bright region can supply a mask on synthetic data while failing real lighting changes. Keep originals and related views in the same scene/person/source group. A near-duplicate image across train and final evaluation can inflate apparent generalization.

![3x3 image. Bright2x2 bottom-right. Threshold gives pixel mask. Box[1,1,3,3].](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.py`.

```python
import numpy as np
image = np.array([[0,0,0],[0,255,255],[0,255,255]])
mask = image > 127
rows, columns = np.where(mask)
box = [int(columns.min()),int(rows.min()),int(columns.max()+1),int(rows.max()+1)]
print(mask.astype(int).tolist())
print(box)
```

Expected output

```text
[[0, 0, 0], [0, 1, 1], [0, 1, 1]]
[1, 1, 3, 3]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3"></a>

## Practical quiz

> [!TIP]
> Move the bright square to the top-left two-by-two region. Compute its mask and half-open box. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.md) · [Fresh retry](practice/21.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md)
- [21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md)
- [21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md)
- [21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md)
- [21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md)
<!-- learning-navigation: start 21.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 5 of 14 in this chapter**
> 📍 Course step 365 of 579 · Current lesson 21.3
>
> **[Next → 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)**
>
> [← Previous · 21.2.1 Choose color only when its signal matters](../02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.png)

<!-- learning-navigation: end 21.3 bottom -->
