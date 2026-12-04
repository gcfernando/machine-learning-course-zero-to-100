<!-- node-id: 21.4.1; role: section -->
# Distinguish object motion from camera motion
<!-- learning-navigation: start 21.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 12 of 14 in this chapter**
> 📍 Course step 372 of 579 · Current lesson 21.4.1
>
> **[Next → 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)**
>
> [← Previous · 21.4 Sample video with a temporal question](README.md#sample-video-with-a-temporal-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-4-1)

<!-- learning-navigation: end 21.4.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What moved between two frames? A keypoint shifts from[2,3] to[5,3],a three-pixel horizontal displacement. If the camera accounts for two of those pixels,the relative residual is one. Optical flow describes apparent image displacement. It relies on assumptions such as brightness consistency and local motion structure,which occlusion,lighting and texture can violate.

Compare raw clips,frame intervals and camera motion before interpreting flow as object velocity. Dividing by elapsed time gives pixels per second,not meters per second without scene calibration. Keep clips from one recording together in validation.

![Apparent displacement[3,0]px. Camera displacement[2,0]px. Residual[1,0]px. Over.5sec ->[2,0]px/sec.](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.4.1.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/04-video/examples/21.4.1.py`.

```python
before = (2.,3.)
after = (5.,3.)
seconds = .5
flow = [b-a for a,b in zip(before,after)]
camera = [2.,0.]
relative = [f-c for f,c in zip(flow,camera)]
print(flow,relative,[x/seconds for x in relative])
```

Expected output

```text
[3.0, 0.0] [1.0, 0.0] [2.0, 0.0]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-4-1"></a>

## Practical quiz

> [!TIP]
> Use camera displacement[1,0]. Compute residual and pixel velocity. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.4.1.md) · [Fresh retry](practice/21.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 21.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 12 of 14 in this chapter**
> 📍 Course step 372 of 579 · Current lesson 21.4.1
>
> **[Next → 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)**
>
> [← Previous · 21.4 Sample video with a temporal question](README.md#sample-video-with-a-temporal-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-4-1)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.1.png)

<!-- learning-navigation: end 21.4.1 bottom -->
