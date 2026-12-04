<!-- node-id: 1.2.1; role: section -->
# Read an array by row and column
<!-- learning-navigation: start 1.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 7 of 17 in this chapter**
> 📍 Course step 15 of 579 · Current lesson 1.2.1
>
> **[Next → 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)**
>
> [← Previous · 1.2 Trace values through a column calculation](README.md#choose-a-tool-for-a-small-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-1)

<!-- learning-navigation: end 1.2.1 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Where is the second van's count for day one? You need the previous topic and Python lists. NumPy stores a numerical grid in an array. This grid has vans as rows and days as columns. Van A carried 2 then 3 parcels. Van B carried 4 then 5.

Write the two rows on paper. There are two rows and two columns, so its shape is (2, 2). Python positions start at zero. Row position 1 is the second van and column position 0 is day one. That cell contains four parcels.

![Day columns = day 1, day 2; Row 0, van A = 2 parcels, 3 parcels; Row 1, van B = 4 parcels, 5 parcels; Cell [1, 0] = 4 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-1.png)

Read the boxes from top to bottom. Cell [1, 0] = 4 parcels is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2-1.py](examples/1-2-1.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2-1.py`.

```python
import numpy as np
counts = np.array([[2, 3], [4, 5]], dtype=np.int64)
print(counts.shape)
print(counts[1, 0])
print((counts + 1).tolist())
```

The expected terminal output is

```text
(2, 2)
4
[[3, 4], [5, 6]]
```

import loads the installed library. as np gives it a short local name. array makes the grid and int64 selects signed whole-number storage. shape reports rows then columns. The comma in [1, 0] separates row and column positions. Adding 1 broadcasts the same one-parcel increment to every cell. tolist displays the result as ordinary Python rows. Replace the first row with [3, 4] and check the new grid. An IndexError at row 2 means the requested third row does not exist. Use row positions 0 and 1.

## Extend the grid without losing its row meaning

Read the two rows as van A's counts 2 and 3 and van B's counts 4 and 5. A colon selects all positions, so values[:,0] takes the first column [2,4]. Adding [10,20] adds one allowance per day across both vans. Matrix multiplication weights each row by [1,2], producing 8 and 14. The diagonal system asks for one times x equals three and two times y equals eight, giving x=3 and y=4. A linear solver works directly on those equations. An inverse also represents a reversal when it exists, but solving avoids explicitly forming an inverse. A seeded generator repeats its draws in the same recorded NumPy environment.

Save or open [array_extensions.py](examples/array_extensions.py) and run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/array_extensions.py` from the course folder.

```python
import numpy as np
values = np.array([[2, 3], [4, 5]], dtype=np.float64)
print(values[:, 0].tolist())
print((values + np.array([10, 20])).tolist())
print((values @ np.array([1, 2])).tolist())
print(np.linalg.solve(np.array([[1., 0.], [0., 2.]]), [3., 8.]).tolist())
rng = np.random.default_rng(42)
draw = rng.integers(0, 10, size=3)
print(draw.tolist())
```

**Guided change.** Change the first row to [1,4], predict the slice and weighted first-row result, then run. Answer and retry are in [the extension key](solutions/array_extensions.md).

<a id="quiz-1-2-1"></a>

## Practical quiz

> [!TIP]
> Use rows [1, 6] and [3, 8]. Print shape, cell [0, 1], and the grid after adding two parcels to every cell. Explain which day and van the selected cell describes.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

The first row has position zero. The second day has position one.

</details>

[Worked answer](solutions/1-2-1.md) · [Fresh retry](practice/1-2-1.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 7 of 17 in this chapter**
> 📍 Course step 15 of 579 · Current lesson 1.2.1
>
> **[Next → 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)**
>
> [← Previous · 1.2 Trace values through a column calculation](README.md#choose-a-tool-for-a-small-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-1.png)

<!-- learning-navigation: end 1.2.1 bottom -->
