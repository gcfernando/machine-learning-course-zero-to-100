<!-- node-id: 21.2; role: topic -->
# Transform images and annotations together
<!-- learning-navigation: start 21.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 3 of 14 in this chapter**
> 📍 Course step 363 of 579 · Current lesson 21.2
>
> **[Next → 21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)**
>
> [← Previous · 21.1 Read pixels and channels before choosing features](../01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-2)

<!-- learning-navigation: end 21.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Will a horizontal flip preserve the label? It may preserve a parcel category but can reverse a written digit or directional sign. A two-column image becomes its column-reversed array. A box's x coordinates must change too. Resizing can distort aspect ratio; padding can preserve it with an explicit border. Crops may remove objects and need updated labels.

Normalize pixels to the expected range and use a pretrained model's own channel statistics and resize contract. Keep random augmentation in training and deterministic preprocessing in evaluation. Color jitter,blur,cutout,mixup,CutMix and RandAugment make different assumptions about labels. Torchvision and Albumentations can coordinate image,mask and box transforms. Verify coordinates using a tiny fixture before scaling.

![Image width 4. Box x interval\[0,2). Horizontal flip. New x interval\[2,4).](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.2.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/02-preprocessing/examples/21.2.py`.

```python
import numpy as np
image = np.array([[1,2,3,4],[5,6,7,8]])
box = [0,0,2,2]
width = image.shape[1]
flipped_box = [width-box[2],box[1],width-box[0],box[3]]
print(image[:,::-1].tolist())
print(flipped_box)
```

Expected output

```text
[[4, 3, 2, 1], [8, 7, 6, 5]]
[2, 0, 4, 2]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Convolution.** Slide a small kernel across neighboring pixels and combine them. An all-ones symmetric 2-by-2 kernel divided by four averages the patch [[0,2],[4,6]] to 3. Shape, padding and stride determine which patches are evaluated.

<a id="quiz-21-2"></a>

## Practical quiz

> [!TIP]
> Use box[1,0,3,2]. Calculate its horizontal flip in width four. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.2.md) · [Fresh retry](practice/21.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md)
<!-- learning-navigation: start 21.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 3 of 14 in this chapter**
> 📍 Course step 363 of 579 · Current lesson 21.2
>
> **[Next → 21.2.1 Choose color only when its signal matters](01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)**
>
> [← Previous · 21.1 Read pixels and channels before choosing features](../01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-2)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.png)

<!-- learning-navigation: end 21.2 bottom -->
