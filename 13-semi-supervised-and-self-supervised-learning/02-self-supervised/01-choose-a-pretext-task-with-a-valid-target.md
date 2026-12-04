<!-- node-id: 13.2.1; role: section -->
# Choose a pretext task with a valid target
<!-- learning-navigation: start 13.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 8 of 14 in this chapter**
> 📍 Course step 249 of 579 · Current lesson 13.2.1
>
> **[Next → 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)**
>
> [← Previous · 13.2 Create supervision from the input itself](README.md#create-supervision-from-the-input-itself)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2-1)

<!-- learning-navigation: end 13.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What should the model reconstruct? Next-token prediction hides future tokens using a causal mask. Masked language modeling hides selected tokens while allowing surrounding context. Masked-image modeling reconstructs hidden image patches. Rotation prediction asks which applied rotation produced an image; a jigsaw task asks about patch arrangement.

The two-dimensional patch example masks one cell and retains its original value as the reconstruction target. Masking must happen after the original image's split assignment. The mask location cannot expose the target through a copied channel. Useful augmentations and pretext tasks depend on the downstream invariances and may reward shortcuts.

![Image[[1,2],[3,4]]. Hide cell[0,1]. Input[[1,None],[3,4]]. Reconstruction target2.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.1.py`.

```python
image = [[1,2],[3,4]]
row, column = 0, 1
target = image[row][column]
masked = [values.copy() for values in image]
masked[row][column] = None
print(masked, target)
```

Expected output

```text
[[1, None], [3, 4]] 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-2-1"></a>

## Practical quiz

> [!TIP]
> Mask cell[1,0]. Show masked input and target. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.1.md) · [Fresh retry](practice/13.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 8 of 14 in this chapter**
> 📍 Course step 249 of 579 · Current lesson 13.2.1
>
> **[Next → 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)**
>
> [← Previous · 13.2 Create supervision from the input itself](README.md#create-supervision-from-the-input-itself)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.1.png)

<!-- learning-navigation: end 13.2.1 bottom -->
