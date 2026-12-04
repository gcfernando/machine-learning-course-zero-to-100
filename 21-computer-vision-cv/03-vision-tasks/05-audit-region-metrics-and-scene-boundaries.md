<!-- node-id: 21.3.5; role: section -->
# Audit region metrics and scene boundaries
<!-- learning-navigation: start 21.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 10 of 14 in this chapter**
> 📍 Course step 370 of 579 · Current lesson 21.3.5
>
> **[Next → 21.4 Sample video with a temporal question](../04-video/README.md#sample-video-with-a-temporal-question)**
>
> [← Previous · 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-3-5)

<!-- learning-navigation: end 21.3.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can average IoU hide a small object failure? Two scenes have IoUs1 and.1. Their macro mean is.55,but the second scene needs review. A pooled pixel metric can be dominated by a larger object. Missing ground-truth boxes can make a correct detection appear false-positive; an annotation mistake can distort every metric.

Split by scene,person or original video according to deployment. Derived crops and adjacent frames stay with their source group. Report object size,support and missing-label coverage. The example verifies grouping before computing an unweighted scene average. A final metric requires a declared matching,threshold and aggregation convention.

![Train scenesA,B. Final sceneC. SceneIoUs1,.1. Mean.55 hides minimum.1.](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.3.5.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/03-vision-tasks/examples/21.3.5.py`.

```python
train_scenes = {"scene-A","scene-B"}
final_scenes = {"scene-C"}
assert train_scenes.isdisjoint(final_scenes)
ious = [1.,.1]
print(sum(ious)/len(ious),min(ious))
```

Expected output

```text
0.55 0.1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-3-5"></a>

## Practical quiz

> [!TIP]
> Add scene-B to final scenes. What fails before any score is interpreted? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.3.5.md) · [Fresh retry](practice/21.3.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 10 of 14 in this chapter**
> 📍 Course step 370 of 579 · Current lesson 21.3.5
>
> **[Next → 21.4 Sample video with a temporal question](../04-video/README.md#sample-video-with-a-temporal-question)**
>
> [← Previous · 21.3.4 Match other vision outputs to their error units](04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-3-5)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/03-vision-tasks/figures/21.3.5.png)

<!-- learning-navigation: end 21.3.5 bottom -->
