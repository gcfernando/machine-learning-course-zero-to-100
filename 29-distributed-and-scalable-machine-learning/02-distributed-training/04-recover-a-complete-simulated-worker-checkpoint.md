<!-- node-id: 29.2.4; role: section -->
# Recover a complete simulated worker checkpoint
<!-- learning-navigation: start 29.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 7 of 9 in this chapter**
> 📍 Course step 462 of 579 · Current lesson 29.2.4
>
> **[Next → 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)**
>
> [← Previous · 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-4)

<!-- learning-navigation: end 29.2.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

What state is needed to continue exactly? A checkpoint contains parameters,optimizer state,completed step,sampling position,RNG state and worker/shard ownership as applicable. A manifest records which shards belong to the same committed step. A partial write must not become the active checkpoint.

The tiny local simulation uses two known gradients and a JSON-compatible complete step record,then resumes a second update. It verifies parity with uninterrupted execution. The associated benchmark measures serial and threaded chunk sums,Python-traced peak memory and a modeled communication payload. These are bounded CPU measurements;they do not establish multi-node scaling efficiency. Expert routing and true distributed restart require additional system tests.

![Start weight1. Step1 weight.75. Save complete step1. Resume step2 ->.5 matches uninterrupted.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.4.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.4.py`.

```python
import json
from tempfile import TemporaryDirectory
from pathlib import Path
weight,rate,gradient = 1.,.1,2.5
first = weight-rate*gradient
with TemporaryDirectory() as folder:
    path = Path(folder)/"checkpoint.json"
    path.write_text(json.dumps({"schema":"sim-v1","step":1,"weight":first,"ranks":[0,1]}))
    saved = json.loads(path.read_text())
    assert saved["schema"]=="sim-v1" and saved["ranks"]==[0,1]
    resumed = saved["weight"]-rate*gradient
continuous = weight-2*rate*gradient
print(resumed,continuous)
assert abs(resumed-continuous)<1e-12
```

Expected output

```text
0.5 0.5
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-2-4"></a>

## Practical quiz

> [!TIP]
> Use gradient4 for both steps. Verify resumed and uninterrupted values. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.4.md) · [Fresh retry](practice/29.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Advanced practical application](../distributed-training-lab.md). Run the actual two-process training,worker-exit detection andcheckpoint restart lab.
<!-- learning-navigation: start 29.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 7 of 9 in this chapter**
> 📍 Course step 462 of 579 · Current lesson 29.2.4
>
> **[Next → 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)**
>
> [← Previous · 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-4)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.4.png)

<!-- learning-navigation: end 29.2.4 bottom -->
