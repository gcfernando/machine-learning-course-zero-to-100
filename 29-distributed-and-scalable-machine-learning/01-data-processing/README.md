<!-- node-id: 29.1; role: topic -->
# Process data in bounded chunks
<!-- learning-navigation: start 29.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 2 of 9 in this chapter**
> 📍 Course step 457 of 579 · Current lesson 29.1
>
> **[Next → 29.2 Synchronize one declared training objective](../02-distributed-training/README.md#synchronize-one-declared-training-objective)**
>
> [← Previous · 29 Distributed and scalable machine learning](../README.md#distributed-and-scalable-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-1)

<!-- learning-navigation: end 29.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can the statistic be computed without loading every row? Sum chunks and accumulate their counts,then divide the total sum by the total count. Averaging chunk means equally is wrong when chunks differ in size. Dask,Polars and DuckDB support bounded or lazy operations;Spark and Ray coordinate work across tasks or machines.

Parquet stores columns efficiently and Arrow supports columnar interchange. Partitioning groups records for pruning or ownership;sharding distributes them across workers. Shuffles move data between workers and can dominate compute. Preserve global split contracts before partitioning. The local example calculates the same mean with uneven chunks and explains why its aggregation is valid.

![Chunk[1,2] sum3,count2. Chunk[3,4,5] sum12,count3. Global sum15,count5. Global mean3.](../../assets/figures/29-distributed-and-scalable-machine-learning/01-data-processing/figures/29.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.1.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/01-data-processing/examples/29.1.py`.

```python
chunks = [[1,2],[3,4,5]]
total = sum(sum(chunk) for chunk in chunks)
count = sum(len(chunk) for chunk in chunks)
print(total,count,total/count)
print("incorrect equal chunk mean",sum(sum(c)/len(c) for c in chunks)/len(chunks))
```

Expected output

```text
15 5 3.0
incorrect equal chunk mean 2.75
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-1"></a>

## Practical quiz

> [!TIP]
> Use chunks[[1],[2,3,4,5]]. Compute weighted global mean and equal-chunk mean. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.1.md) · [Fresh retry](practice/29.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 29.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 2 of 9 in this chapter**
> 📍 Course step 457 of 579 · Current lesson 29.1
>
> **[Next → 29.2 Synchronize one declared training objective](../02-distributed-training/README.md#synchronize-one-declared-training-objective)**
>
> [← Previous · 29 Distributed and scalable machine learning](../README.md#distributed-and-scalable-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-1)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/01-data-processing/figures/29.1.png)

<!-- learning-navigation: end 29.1 bottom -->
