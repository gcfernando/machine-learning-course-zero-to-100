<!-- node-id: 21.6; role: topic -->
# Preserve preprocessing through deployment
<!-- learning-navigation: start 21.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 14 of 14 in this chapter**
> 📍 Course step 374 of 579 · Current lesson 21.6
>
> **[Next → 22 Recommender systems](../../22-recommender-systems/README.md#recommender-systems)**
>
> [← Previous · 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-21-6)

<!-- learning-navigation: end 21.6 top -->

[Chapter](../README.md) · [Home](../../README.md)

Will the edge model see the same tensor? A uint8 pixel128 becomes128/255 before inference. Quantization maps floating values to a bounded integer range using a scale and zero point. Pruning removes selected weights or structures. Both can change accuracy,calibration and hardware latency. Measure on the target device rather than inferring speed from file size.

ONNX Runtime,TensorRT,LiteRT and Core ML provide different deployment environments. Record export opset,runtime,layout,dtype,label map and preprocessing version. Compare trusted exported outputs with the original on representative and invalid inputs. A small input contract check below illustrates the first boundary before an actual runtime export.

![Pixel128uint8. Normalize128/255. Quantize with scale1/255. Reload value.501961 within tolerance.](../../assets/figures/21-computer-vision-cv/06-deployment/figures/21.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 Pillow==11.1.0`. Open the [supplied script](examples/21.6.py), or save the following complete code at that path. Run `python 21-computer-vision-cv/06-deployment/examples/21.6.py`.

```python
import numpy as np
pixel = np.array([128],dtype=np.uint8)
normalized = pixel.astype(np.float32)/255
scale, zero_point = 1/255,0
quantized = np.clip(np.round(normalized/scale)+zero_point,0,255).astype(np.uint8)
restored = (quantized.astype(float)-zero_point)*scale
print(quantized.tolist(),np.round(restored,6).tolist())
assert np.allclose(restored,normalized,atol=1/255)
```

Expected output

```text
[128] [0.501961]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-21-6"></a>

## Practical quiz

> [!TIP]
> Use pixel64. Report quantized and restored values with the same contract. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/21.6.md) · [Fresh retry](practice/21.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections



[Advanced practical application](../edge-export-lab.md). Export a fitted classifier to ONNX andmeasure a trusted CPU reload.
<!-- learning-navigation: start 21.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 14 of 14 in this chapter**
> 📍 Course step 374 of 579 · Current lesson 21.6
>
> **[Next → 22 Recommender systems](../../22-recommender-systems/README.md#recommender-systems)**
>
> [← Previous · 21.5 Inspect image-text similarity and grounding](../05-multimodal/README.md#inspect-image-text-similarity-and-grounding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-21-6)
> 🔎 [Open full-size figure](../../assets/figures/21-computer-vision-cv/06-deployment/figures/21.6.png)

<!-- learning-navigation: end 21.6 bottom -->
