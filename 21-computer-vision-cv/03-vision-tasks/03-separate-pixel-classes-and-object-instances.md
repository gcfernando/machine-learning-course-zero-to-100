<!-- node-id: 21.3.3; role: section -->
# Separate pixel classes and object instances
<!-- learning-navigation: start 21.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 8 of 14 in this chapter**
> 📍 Course step 368 of 579 · Current lesson 21.3.3
>
> **[Next → 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)**
>
> [← Previous · 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-3)

<!-- learning-navigation: end 21.3.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

How many pixels agree? A target mask has three positive pixels and the predicted mask has two. Both predicted positives are correct. Intersection2,union3 gives IoU2/3. Dice is twice intersection divided by the sum of positive sizes,4/5. Background accuracy can look high when foreground is rare.

Semantic segmentation labels a class per pixel. Instance segmentation separates objects of the same class. Panoptic segmentation combines instance-aware things and region-like stuff. U-Net and DeepLab are semantic architectures; Mask R-CNN supplies instance masks. Promptable systems such as SAM condition masks on prompts,but prompts and selection rules are part of evaluation. Empty-mask conventions and aggregation across images/classes must be declared.

![Target positives3. Predicted positives2. Intersection2;union3. IoU.666667;Dice.8.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.3.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.3.py`.

```python
import numpy as np
truth = np.array([[1,1],[1,0]],dtype=bool)
pred = np.array([[1,0],[1,0]],dtype=bool)
intersection = np.logical_and(truth,pred).sum()
union = np.logical_or(truth,pred).sum()
print(round(float(intersection/union),6))
print(round(float(2*intersection/(truth.sum()+pred.sum())),6))
```

Expected output

```text
0.666667
0.8
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3-3"></a>

## Practical quiz

> [!TIP]
> Set prediction equal to truth. Compute IoU and Dice. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.3.md) · [Fresh retry](practice/21.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 8 of 14 in this chapter**
> 📍 Course step 368 of 579 · Current lesson 21.3.3
>
> **[Next → 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)**
>
> [← Previous · 21.3.2 Evaluate boxes with the same coordinate convention](02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-3)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.3.png)

<!-- learning-navigation: end 21.3.3 bottom -->
