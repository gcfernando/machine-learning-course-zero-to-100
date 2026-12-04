<!-- node-id: 21.2.1; role: section -->
# Choose color only when its signal matters
<!-- learning-navigation: start 21.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 4 of 14 in this chapter**
> 📍 Course step 364 of 579 · Current lesson 21.2.1
>
> **[Next → 21.3 Choose outputs for the vision question](../03-vision-tasks/README.md#choose-outputs-for-the-vision-question)**
>
> [← Previous · 21.2 Transform images and annotations together](README.md#transform-images-and-annotations-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-2-1)

<!-- learning-navigation: end 21.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could grayscale erase the class distinction? A red patch and a green patch can have different RGB vectors but similar intensities. Grayscale reduces a three-channel image to one channel and can save storage,but it can discard signal such as traffic-light color. Decide using the task and representative data.

The tiny red/green pair converts with Pillow's luminance convention and displays shapes. This is a preprocessing comparison,not a classifier evaluation. Match the same conversion during fitting and inference. When augmentation changes geometry,update boxes,masks and keypoints. Original PDF page5's grayscale example is conditional on relevance of color.

![RGB red[255,0,0]. RGB green[0,255,0]. Grayscale shape1x2. Intensities76,150.](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.2.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/02-preprocessing/examples/21.2.1.py`.

```python
import numpy as np
from PIL import Image
rgb = np.array([[[255,0,0],[0,255,0]]],dtype=np.uint8)
gray = np.array(Image.fromarray(rgb).convert("L"))
print(rgb.shape, gray.shape)
print(gray.tolist())
```

Expected output

```text
(1, 2, 3) (1, 2)
[[76, 150]]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-2-1"></a>

## Practical quiz

> [!TIP]
> Replace the second pixel with blue[0,0,255]. Predict shape and inspect intensity. Explain why color names cannot be recovered uniquely. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.2.1.md) · [Fresh retry](practice/21.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 4 of 14 in this chapter**
> 📍 Course step 364 of 579 · Current lesson 21.2.1
>
> **[Next → 21.3 Choose outputs for the vision question](../03-vision-tasks/README.md#choose-outputs-for-the-vision-question)**
>
> [← Previous · 21.2 Transform images and annotations together](README.md#transform-images-and-annotations-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-2-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/02-preprocessing/figures/21.2.1.png)

<!-- learning-navigation: end 21.2.1 bottom -->
