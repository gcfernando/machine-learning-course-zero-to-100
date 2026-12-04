<!-- node-id: 21.4; role: topic -->
# Sample video with a temporal question
<!-- learning-navigation: start 21.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 11 of 14 in this chapter**
> 📍 Course step 371 of 579 · Current lesson 21.4
>
> **[Next → 21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)**
>
> [← Previous · 21.3.5 Audit region metrics and scene boundaries](../03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-4)

<!-- learning-navigation: end 21.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could frame sampling miss a short event? A clip has frames at0,1,2,3 seconds. Sampling every two seconds sees0 and2. An event appearing only at1 can disappear. State frame rate,clip duration,sampling and label time window. Action recognition assigns an activity to a clip; temporal localization additionally identifies its interval.

3D CNNs learn spatiotemporal filters,two-stream models combine appearance and motion,and video transformers model sequences of tokens. A temporal model still needs scene/subject/source separation. Randomly splitting nearby clips from one recording can leak background and identity. Compare equal sampling budgets and inspect small or short events.

![Frames0–7. Even samples0,2,4,6. Event only1,3. Event missed.](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.4.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/04-video/examples/21.4.py`.

```python
frames = list(range(8))
sampled = frames[::2]
event_frames = {1,3}
print(sampled)
print("event observed",bool(set(sampled)&event_frames))
```

Expected output

```text
[0, 2, 4, 6]
event observed False
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-4"></a>

## Practical quiz

> [!TIP]
> Sample starting at frame1 with stride2. Does the event appear? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.4.md) · [Fresh retry](practice/21.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md)
<!-- learning-navigation: start 21.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 11 of 14 in this chapter**
> 📍 Course step 371 of 579 · Current lesson 21.4
>
> **[Next → 21.4.1 Distinguish object motion from camera motion](01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)**
>
> [← Previous · 21.3.5 Audit region metrics and scene boundaries](../03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-4)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/04-video/figures/21.4.png)

<!-- learning-navigation: end 21.4 bottom -->
