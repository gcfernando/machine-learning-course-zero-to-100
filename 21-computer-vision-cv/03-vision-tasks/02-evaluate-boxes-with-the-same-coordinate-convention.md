<!-- node-id: 21.3.2; role: section -->
# Evaluate boxes with the same coordinate convention
<!-- learning-navigation: start 21.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 7 of 14 in this chapter**
> 📍 Course step 367 of 579 · Current lesson 21.3.2
>
> **[Next → 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)**
>
> [← Previous · 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-2)

<!-- learning-navigation: end 21.3.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

How much do two boxes overlap? Use half-open coordinates[x1,y1,x2,y2]. A=[0,0,2,2] and B=[1,1,3,3] each have area4. Their intersection is the unit square[1,1,2,2],area1. Union4+4-1=7,so IoU is1/7. Match predictions to ground-truth objects by class and IoU before calculating precision/recall.

Anchors supply candidate box shapes; NMS removes overlapping candidate detections by a declared score order and threshold. Two-stage detectors propose then classify regions,one-stage families predict candidates densely,and DETR-family models formulate set prediction with matching. mAP aggregates precision-recall evidence under a specified benchmark convention,IoU thresholds and class averaging. A single IoU value is not mAP.

![BoxA area4. BoxB area4. Intersection1;union7. IoU1/7=.142857.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.2.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.2.py`.

```python
def iou(a,b):
    width = max(0,min(a[2],b[2])-max(a[0],b[0]))
    height = max(0,min(a[3],b[3])-max(a[1],b[1]))
    intersection = width*height
    area = lambda q:(q[2]-q[0])*(q[3]-q[1])
    union = area(a)+area(b)-intersection
    return intersection/union if union else None
print(round(iou([0,0,2,2],[1,1,3,3]),6))
```

Expected output

```text
0.142857
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3-2"></a>

## Practical quiz

> [!TIP]
> Compare A with[0,0,1,1]. Compute IoU and whether it meets thresholds.25 and.5. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.2.md) · [Fresh retry](practice/21.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 7 of 14 in this chapter**
> 📍 Course step 367 of 579 · Current lesson 21.3.2
>
> **[Next → 21.3.3 Separate pixel classes and object instances](03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)**
>
> [← Previous · 21.3.1 Classify a small image before scaling architectures](01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-2)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.2.png)

<!-- learning-navigation: end 21.3.2 bottom -->
