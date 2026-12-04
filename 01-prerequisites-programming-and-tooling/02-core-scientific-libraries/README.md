<!-- node-id: 1.2; role: topic -->
# Choose a tool for a small table
<!-- learning-navigation: start 1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 6 of 17 in this chapter**
> 📍 Course step 14 of 579 · Current lesson 1.2
>
> **[Next → 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)**
>
> [← Previous · 1.1.3 Diagnose and recover from file, import and type errors](../01-python-for-machine-learning/03-trace-debug-test.md#trace-debug-and-test-a-python-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2)

<!-- learning-navigation: end 1.2 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

How many parcels did two vans carry? You need the lists, variables and function calls from §1.1.1 and the addition from §33.1.1. A library is saved code you can import. Begin with ordinary Python so the data has meaning before a new library takes over.

Van A carried two parcels and van B carried five. Count on from two by five steps to get seven. The two counts form one column of two rows. A numerical library can calculate on that column, a table library can keep the van names beside it, and a plotting library can make a picture. Each starts from the same two counts.

![Van A = 2 parcels; Van B = 5 parcels; Total = 7 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2.png)

Read the boxes from top to bottom. Total = 7 parcels is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2.py](examples/1-2.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2.py`.

```python
counts = [2, 5]
print(len(counts))
print(sum(counts))
```

The expected terminal output is

```text
2
7
```

len counts the entries and prints 2 vans. sum adds their values and prints 7 parcels. Change the second count from 5 to 6. The number of vans stays 2 and the total becomes 8. If you type Sum with a capital S, Python reports an unknown name. Built-in names use the spelling shown here.

<a id="quiz-1-2"></a>

## Practical quiz

> [!TIP]
> Three vans carried 1, 4 and 6 parcels. Change the list, run both calculations and explain why the two outputs measure different things.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Count entries before adding their contents.

</details>

[Worked answer](solutions/1-2.md) · [Fresh retry](practice/1-2.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


## Install the tested libraries

From the course folder run the command below with the same Python interpreter used for examples. Library installation requires a network connection when wheels are absent from the local cache. The scripts use local synthetic data after setup.

```powershell
python -m pip install numpy==2.2.3 pandas==2.2.3 matplotlib==3.10.0
```

Run each section before continuing. This batch teaches array basics, table filtering and a saved plot. The remaining subject inventory for these sections is recorded in the source and scope log.


[Machine-learning library families](04-machine-learning-libraries.md) · [Array shape, ownership and memory](05-array-and-table-operations.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 6 of 17 in this chapter**
> 📍 Course step 14 of 579 · Current lesson 1.2
>
> **[Next → 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)**
>
> [← Previous · 1.1.3 Diagnose and recover from file, import and type errors](../01-python-for-machine-learning/03-trace-debug-test.md#trace-debug-and-test-a-python-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2.png)

<!-- learning-navigation: end 1.2 bottom -->
