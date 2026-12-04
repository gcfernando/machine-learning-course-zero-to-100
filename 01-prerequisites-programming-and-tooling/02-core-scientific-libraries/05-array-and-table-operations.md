<!-- node-id: 1.2.5; role: section -->
# Trace shape, ownership and memory
<!-- learning-navigation: start 1.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 11 of 17 in this chapter**
> 📍 Course step 19 of 579 · Current lesson 1.2.5
>
> **[Next → 1.3 Explain a data boundary with a concrete record](../03-supporting-tools/README.md#move-a-record-between-representations)**
>
> [← Previous · 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-5)

<!-- learning-navigation: end 1.2.5 top -->

What can change when you edit a slice? Finish NumPy indexing first. A view refers to existing storage. A copy owns separate storage.

A 2 by 3 grid contains six int64 values. Each uses eight bytes, so its buffer uses 48 bytes. Taking its first row produces three values. A basic slice is a view. Changing its first value changes the original grid. Make a copy when the next operation should work on independent values. A sparse matrix stores positions as well as nonzero values. It can cost more memory for a tiny dense grid.

![Shape before slice     2 rows by 3 columns. int64 dense buffer     6 * 8 = 48 bytes. First row view         shares original memory. Explicit copy          independent memory](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.5.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.2.5.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1.2.5.py
```

```python
import numpy as np
from scipy.sparse import csr_matrix
from timeit import repeat

grid = np.arange(6, dtype=np.int64).reshape(2, 3)
view = grid[0, :]
copied = grid[0, :].copy()
view[0] = 9
print(grid.tolist(), copied.tolist())
print(grid.shape, view.shape, grid.dtype.name, grid.nbytes)
print((grid + np.array([10, 20, 30])).tolist())
sparse = csr_matrix(grid)
print("sparse bytes", sparse.data.nbytes + sparse.indices.nbytes + sparse.indptr.nbytes)
counts = np.arange(10_000)
loop = lambda: sum(int(x) * 2 for x in counts)
vector = lambda: int((counts * 2).sum())
assert loop() == vector()
loop_seconds = min(repeat(loop, number=2, repeat=3))
vector_seconds = min(repeat(vector, number=2, repeat=3))
print("same results", loop() == vector())
print("positive measured times", loop_seconds > 0 and vector_seconds > 0)
```

Expected output

```text
[[9, 1, 2], [3, 4, 5]] [0, 1, 2]
(2, 3) (3,) int64 48
[[19, 21, 32], [13, 24, 35]]
sparse bytes 84
same results True
positive measured times True
```

`reshape` interprets the same six sequential values in two rows. The added vector has one value per column and broadcasts across both rows. Shapes must align from the right, with matching dimensions or a size of one. A length-two vector cannot be added to three-column rows. The sparse byte count includes data, indices and row pointers. For memory planning also consider temporary arrays and object overhead. The benchmark repeats each calculation and checks equality before comparing times. To see the actual seconds, add `print(loop_seconds, vector_seconds)`. Concurrency means tasks can make progress in overlapping periods. Parallelism means simultaneous execution on resources. See the efficient-code lesson for thread and process choices.

<a id="quiz-1-2-5"></a>

## Practical quiz

> [!TIP]
> Change the grid to np.arange(8).reshape(2,4). Keep the first-row slice, replace the broadcast vector by [10,20,30,40], and predict the buffer bytes before running. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.2.5.md) · [Fresh retry](practice/1.2.5.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 11 of 17 in this chapter**
> 📍 Course step 19 of 579 · Current lesson 1.2.5
>
> **[Next → 1.3 Explain a data boundary with a concrete record](../03-supporting-tools/README.md#move-a-record-between-representations)**
>
> [← Previous · 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-5)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.5.png)

<!-- learning-navigation: end 1.2.5 bottom -->
