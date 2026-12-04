<!-- node-id: 21.3.4; role: section -->
# Match other vision outputs to their error units
<!-- learning-navigation: start 21.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 9 of 14 in this chapter**
> 📍 Course step 369 of 579 · Current lesson 21.3.4
>
> **[Next → 21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)**
>
> [← Previous · 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-4)

<!-- learning-navigation: end 21.3.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

How far is a predicted landmark from its target? A two-coordinate keypoint[3,4] is five pixels from[0,0]. Normalize by a meaningful scale only when the task defines one. Pose assembles keypoints; tracking maintains identities across frames; OCR produces text that needs character/word error measures; retrieval ranks images by embeddings.

Depth and3D point clouds require coordinate frames,units and calibration. Optical flow estimates apparent image motion rather than direct world motion. Face recognition and biometric matching need specific privacy,fairness and access evaluation. A geometric pixel-distance example avoids collecting biometric data and demonstrates the output/metric contract.

![Target keypoint[0,0]. Prediction[3,4]. Squared error9+16. Euclidean distance5pixels.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.4.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.4.py`.

```python
import math
predicted = (3,4)
truth = (0,0)
distance = math.dist(predicted,truth)
print(distance,"pixels")
```

Expected output

```text
5.0 pixels
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3-4"></a>

## Practical quiz

> [!TIP]
> Use predicted(6,8) and target(0,0). Report pixel distance. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.4.md) · [Fresh retry](practice/21.3.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 9 of 14 in this chapter**
> 📍 Course step 369 of 579 · Current lesson 21.3.4
>
> **[Next → 21.3.5 Audit region metrics and scene boundaries](05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)**
>
> [← Previous · 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-4)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.4.png)

<!-- learning-navigation: end 21.3.4 bottom -->
