<!-- node-id: 21.5; role: topic -->
# Inspect image-text similarity and grounding
<!-- learning-navigation: start 21.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 13 of 14 in this chapter**
> 📍 Course step 373 of 579 · Current lesson 21.5
>
> **[Next → 21.6 Preserve preprocessing through deployment](../06-deployment/README.md#preserve-preprocessing-through-deployment)**
>
> [← Previous · 21.4.1 Distinguish object motion from camera motion](../04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-5)

<!-- learning-navigation: end 21.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which caption matches an image representation? A two-coordinate image vector[1,0] aligns with a caption vector[1,0] and is perpendicular to[0,1]. Cosine similarity compares normalized direction. CLIP-style training aligns image-text pairs using contrastive objectives. Image captioning generates text; visual question answering conditions on an image and a question.

A high embedding similarity alone does not establish a caption's factual accuracy or object location. Evaluate grounding,small objects,counting,negation and out-of-domain images with appropriate references. Generation also needs licenses,content controls and held-out comparisons. The vector toy explains one matching score and claims no language or visual understanding capability.

![Image vector[1,0]. Caption0[1,0]. Caption1[0,1]. Cosine similarities1,0.](../../assets/figures/21-computer-vision-cv/05-multimodal/figures/21.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.5.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/05-multimodal/examples/21.5.py`.

```python
import numpy as np
image = np.array([1.,0.])
captions = np.array([[1.,0.],[0.,1.]])
similarities = captions @ image / (np.linalg.norm(captions,axis=1)*np.linalg.norm(image))
print(similarities.tolist())
print(int(np.argmax(similarities)))
```

Expected output

```text
[1.0, 0.0]
0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-5"></a>

## Practical quiz

> [!TIP]
> Use image[0,1]. Which caption index wins? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.5.md) · [Fresh retry](practice/21.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 21.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 13 of 14 in this chapter**
> 📍 Course step 373 of 579 · Current lesson 21.5
>
> **[Next → 21.6 Preserve preprocessing through deployment](../06-deployment/README.md#preserve-preprocessing-through-deployment)**
>
> [← Previous · 21.4.1 Distinguish object motion from camera motion](../04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-5)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/05-multimodal/figures/21.5.png)

<!-- learning-navigation: end 21.5 bottom -->
