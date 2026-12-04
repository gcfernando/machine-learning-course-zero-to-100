<!-- node-id: 21.1; role: topic -->
# Read pixels and channels before choosing features
<!-- learning-navigation: start 21.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 2 of 14 in this chapter**
> 📍 Course step 362 of 579 · Current lesson 21.1
>
> **[Next → 21.2 Transform images and annotations together](../02-preprocessing/README.md#transform-images-and-annotations-together)**
>
> [← Previous · 21 Computer vision from pixels to deployment contracts](../README.md#computer-vision-from-pixels-to-deployment-contracts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-1)

<!-- learning-navigation: end 21.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What numbers make a picture? An 8-bit grayscale pixel stores one integer from0 to255. RGB stores three channels per pixel. An image array commonly has height,width,channels,while some model APIs expect channels,height,width. Check the layout explicitly. HSV separates hue,saturation and value; LAB offers another color representation. Conversions change interpretation,not the underlying scene.

Filtering combines neighboring pixels; Sobel estimates directional intensity changes and Canny adds smoothing,edge selection and connectivity. Morphology expands or shrinks binary shapes. Histogram equalization redistributes intensity contrast. SIFT,HOG and ORB summarize local patterns for lightweight classical matching. OpenCV,Pillow and scikit-image provide these operations. The tiny image exposes shape and normalization before model training.

![Grayscale2x2 pixels. Values0,64,128,255. float division by255. Normalized0,.25098,.501961,1.](../../assets/figures/21-computer-vision-cv/01-image-fundamentals/figures/21.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/01-image-fundamentals/examples/21.1.py`.

```python
import numpy as np
image = np.array([[0,64],[128,255]],dtype=np.uint8)
print(image.shape, image.dtype)
print(np.round(image.astype(np.float32)/255,6).tolist())
print("horizontal change", (image.astype(int)[:,1]-image.astype(int)[:,0]).tolist())
```

Expected output

```text
(2, 2) uint8
[[0.0, 0.2509799897670746], [0.5019609928131104, 1.0]]
horizontal change [64, 127]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-1"></a>

## Practical quiz

> [!TIP]
> Replace bottom-right255 with128. Report the normalized bottom row and explain why converting to float happens before division. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.1.md) · [Fresh retry](practice/21.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 21.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 2 of 14 in this chapter**
> 📍 Course step 362 of 579 · Current lesson 21.1
>
> **[Next → 21.2 Transform images and annotations together](../02-preprocessing/README.md#transform-images-and-annotations-together)**
>
> [← Previous · 21 Computer vision from pixels to deployment contracts](../README.md#computer-vision-from-pixels-to-deployment-contracts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/01-image-fundamentals/figures/21.1.png)

<!-- learning-navigation: end 21.1 bottom -->
