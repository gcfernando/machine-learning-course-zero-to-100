<!-- node-id: 1.3.4; role: section -->
# Estimate a computation before choosing hardware
<!-- learning-navigation: start 1.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 16 of 17 in this chapter**
> 📍 Course step 24 of 579 · Current lesson 1.3.4
>
> **[Next → 1.3.5 Validate a local data exchange without changing identities](05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)**
>
> [← Previous · 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-4)

<!-- learning-navigation: end 1.3.4 top -->

Will a tiny parcel calculation need an accelerator? First compare the work and transfer sizes. A CPU runs general program instructions. GPUs execute many similar numerical operations in parallel. TPUs are accelerators designed for tensor operations.

Multiplying a 2 by 3 matrix by a 3 by 4 matrix produces a 2 by 4 result. Each output combines three products. That is 24 multiplications. A float32 result stores eight values using 32 bytes. A device also needs its inputs, intermediate results and runtime memory. Moving a small job can take longer than computing it locally.

![Input A shape     2 by 3. Input B shape     3 by 4. Output shape      2 by 4. Multiplications   2 * 3 * 4 = 24](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.4.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.3.4.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1.3.4.py
```

```python
import numpy as np

a = np.arange(6, dtype=np.float32).reshape(2, 3)
b = np.ones((3, 4), dtype=np.float32)
result = a @ b
print(result.tolist())
print(result.shape, result.nbytes)
print("multiplications", 2 * 3 * 4)
print("input bytes", a.nbytes + b.nbytes)
```

Expected output

```text
[[3.0, 3.0, 3.0, 3.0], [12.0, 12.0, 12.0, 12.0]]
(2, 4) 32
multiplications 24
input bytes 72
```

`@` performs matrix multiplication. Each first-row output is zero plus one plus two, giving three. Each second-row output is three plus four plus five, giving twelve. CUDA is NVIDIA's device programming platform. CUDA code needs compatible drivers, runtime and hardware. Framework device APIs can inspect availability before moving tensors. Always retain a CPU path for this course. A cloud notebook supplies a remote interactive environment. Managed ML platforms such as SageMaker, Vertex AI and Azure ML add job submission, tracking, artifacts and deployment. Compare the measured runtime, memory, setup, data location and ongoing resource cost before choosing one. This local exercise makes no cloud account or GPU requirement. A remote restart may discard a notebook's local files, so retain required inputs and outputs in a durable location you control.

<a id="quiz-1-3-4"></a>

## Practical quiz

> [!TIP]
> Predict the result of a 2 by 2 matrix containing [[1,2],[3,4]] multiplied by a 2 by 1 matrix of ones. Calculate multiplication count and result bytes, then run. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.3.4.md) · [Fresh retry](practice/1.3.4.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 16 of 17 in this chapter**
> 📍 Course step 24 of 579 · Current lesson 1.3.4
>
> **[Next → 1.3.5 Validate a local data exchange without changing identities](05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip)**
>
> [← Previous · 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-4)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.4.png)

<!-- learning-navigation: end 1.3.4 bottom -->
