# Export and reload a vision classifier through ONNX Runtime

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** When you export the fitted model, how will you check its outputs on identical input? Use [the data in lesson 21.6](06-deployment/README.md#lesson-21-6-step-4) and [its worked reasoning](06-deployment/README.md#lesson-21-6-step-5) to make a prediction. After the lab, [trace the application response](06-deployment/README.md#lesson-21-6-step-7) and [try the lesson exercise](06-deployment/README.md#lesson-21-6-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Use a separate Python 3.12 environment and install the [pinned advanced dependencies](../docs/advanced-application-requirements.txt) with `python -m pip install --no-cache-dir -r docs/advanced-application-requirements.txt`. From the course root run `python 21-computer-vision-cv/edge_onnx.py`. The lab uses an original tiny image task and CPU inference. [Source](edge_onnx.py) | [Observed report](edge-evidence/report.json) | [Exported ONNX artifact](edge-evidence/bars.onnx)

## Fit before exporting

Generate 4 by 4 grayscale images with vertical or horizontal bright bars and fixed-seed noise. Sixteen source groups provide 32 training images; four disjoint groups provide 8 final images. Normalize uint8 pixels by 255 and flatten in row-major order to 16 float32 features. Fit StandardScaler and logistic regression on training images only. Keep the two-class ordering fixed as vertical 0, horizontal 1.

The converter includes both fitted scaler and classifier in the exported graph. The graph records schema `synthetic-bars-v1` and opset 17. The raw-image preprocessing remains an explicit application contract and must match at deployment. The model file is 803 bytes in the observed run.

## Verify the runtime boundary

Load only bytes matching the separately approved SHA256, check the ONNX graph and schema metadata, and request CPUExecutionProvider with one intra-op and one inter-op thread. The loader bounds artifact size for this educational fixture. A checksum supplies identity relative to the approval decision; it does not itself assess a model's behavior.

All 8 final predictions matched the original scikit-learn pipeline, with 8 correct labels on this synthetic fixture. Maximum probability difference was about 6.3e-8, below the declared 1e-5 tolerance. A new session reloaded the saved artifact and matched again. Four invalid inputs exercised dtype, width, nonfinite values and out-of-range normalized pixels. Corrupted bytes and incompatible metadata were rejected, and the approved artifact recovered its predictions.

## Benchmark the measured calls

After 20 warmups, each configuration runs 200 timed calls. The report gives median and linear-interpolated p95 for the original pipeline, single-image ONNX inference and an 8-image ONNX batch. One observed run had medians about .44 ms, .028 ms and .040 ms respectively. These include the ONNX wrapper's validation and exclude image decoding, normalization, transport and queueing. The session load took about 12 ms. Timing changes with machine load and runtime versions.

This is an actual CPU export/reload benchmark. Mobile/GPU acceleration, physical edge power, memory and thermal conditions require testing on the target device. The 8 final images cannot establish robustness on real cameras or new visual classes.

## Practical task

Before running a copy, write down the input dtype, shape, range, label mapping and preprocessing version. Send a float64 array to the exported-model wrapper and explain the rejection. Then change only the schema metadata in a copy while supplying that copy's checksum. Determine which check still rejects it.

<details><summary><strong>Worked answer</strong></summary>

The wrapper requires float32 batches of 1 to 64 rows and 16 features with finite values in [0,1]. Float64 violates that contract. A changed checksum can approve a byte identity, but the independently expected `synthetic-bars-v1` schema still rejects incompatible metadata. Restore approved bytes and verify output parity before returning to service.

</details>

**Retry.** Explain why resizing an image to 4 by 4 and flattening it differently could produce valid-shaped but incorrect inputs. Demonstrate the array order explicitly in a copy before requesting any new model evaluation.

<details><summary><strong>Retry answer</strong></summary>

Row-major and column-major flattening can produce the same length with different coordinate meanings. The runtime cannot recover the intended spatial mapping from shape alone. Include a known pixel-position fixture in the preprocessing contract, and obtain fresh evaluation evidence if the actual deployed representation changes.

</details>

[sklearn-onnx documentation](https://onnx.ai/sklearn-onnx/) | [ONNX Runtime Python](https://onnxruntime.ai/docs/get-started/with-python.html) | [Chapter](README.md)


## Connection to the shared call project

The ONNX miniature preserves the image model's preprocessing and classes. Test the analogous property in the tabular app by comparing the full response for one earlier contact by email before and after reload.

From the course folder, run `python projects/pre-call/course_cases.py reload`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
