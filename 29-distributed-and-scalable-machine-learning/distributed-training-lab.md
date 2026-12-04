# Train across two real local CPU workers

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** After a worker exits, which saved state lets training resume at a known step? Use [the data in lesson 29.2](02-distributed-training/README.md#lesson-29-2-step-4) and [its worked reasoning](02-distributed-training/README.md#lesson-29-2-step-5) to make a prediction. After the lab, [trace the application response](02-distributed-training/README.md#lesson-29-2-step-7) and [try the lesson exercise](02-distributed-training/README.md#lesson-29-2-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

From the course root run `python 29-distributed-and-scalable-machine-learning/distributed_cpu.py`. Install NumPy 2.2.3 first. The script starts two separate Python processes, sends the same model weights to each, receives gradient sums through pipes, and applies one synchronized update in the coordinator. [Source](distributed_cpu.py) | [Observed report](distributed-evidence/report.json)

## What the workers learn

Eighty original synthetic observations follow y = 3 + 2x. The design has an intercept column and one numeric feature. Rank zero owns forty observations and rank one owns the other forty. Each returns twice X-transpose times the residual, without dividing locally. The coordinator adds the two gradient sums, divides by all eighty observations, and applies learning rate .1. Every worker must answer before the next update. This is a synchronous data-parallel parameter-server arrangement on one host.

The fifty-step run matches a serial full-batch calculation at every step within 1e-12. Its final weights are approximately [2.999941, 1.999978]. The reported squared error is on the fitting observations and checks optimization behavior. The report records worker process IDs and partition counts as evidence of actual process execution.

## Recover after a real worker exit

After twenty complete steps, commit a JSON checkpoint containing weights, completed step, learning rate, optimizer name, rank ownership and training-data checksum. Because this run uses fixed full-batch updates, no changing sampler or random generator state is needed after data generation. A mini-batch algorithm would need that additional state.

The test then makes rank zero exit with code seven. The coordinator detects the broken worker channel and stops that attempt. New worker processes resume from the approved committed checkpoint and reach the same final weights as uninterrupted execution. A modified checkpoint checksum is rejected before use; approved bytes are then restored and rechecked. This exercise recovers the committed step and does not promise to preserve in-flight work.

A fresh 79-observation check gives workers 40 and 39 rows. Their sum/count aggregation matches the serial update. Equal averaging of local means would give a different objective when shard sizes differ.

## Interpret timing and payload measurements

An earlier author run recorded about 0.00037 seconds for the serial update loop and 0.30 seconds for spawning, training and shutting down the two workers. The linked report records the latest execution, so its timings can differ. These timings have different measured scopes, which the report names explicitly. Process startup and IPC dominate this tiny workload. No GPU, multi-host interconnect or distributed-library speedup was measured.

Each step sends two float64 gradient coordinates per worker, or 32 numeric payload bytes across two workers. Pipe serialization, parameter broadcast and control messages add overhead beyond that count. Real systems also need worker failure policy, collective ordering, shared checkpoint storage and membership recovery.

## Practical task

Before opening the answer, explain how the global gradient should change when one worker has 40 examples and the other 39. Use the script's unequal-shard check to verify your reasoning, and record the source/data hashes. The checkpoint is temporary and is removed when the script finishes. For the counterexample, copy `distributed_cpu.py` to a personal folder and change only `completed_step=20` to `completed_step=19`, while keeping the twenty fitting updates before the commit. Predict which end-to-end parity check should fail, run that copy, and explain which consistency checks a robust loader needs beyond checksum approval. The copy deliberately approves its own inconsistent state, so this tests meaning beyond byte identity.

<details><summary><strong>Worked answer</strong></summary>

Sum the two unnormalized gradient vectors and divide by 79. If workers return local means, multiply each by its row count before adding. A checkpoint step must be consistent with its weights, optimizer/sampler state, rank manifest and data version. A checksum only establishes identity relative to an approval record.

</details>

**Retry.** Consider shard sizes 20 and 60 with local mean gradients 1 and 3. Compute the global mean gradient and the next weight from weight 1 at rate 0.1.

<details><summary><strong>Retry answer</strong></summary>

The global mean is `(20 * 1 + 60 * 3) / 80 = 2.5`. The next weight is 0.75. An unweighted average would produce 2 and weight 0.8.

</details>

[Python multiprocessing](https://docs.python.org/3.12/library/multiprocessing.html) | [PyTorch distributed concepts](https://docs.pytorch.org/docs/2.15/distributed.html) | [Chapter](README.md)


## Connection to the shared call project

Use the four-call chunk comparison to test the ordering of distributed results. For training, combine worker contributions with the number of examples each worker actually processed.

From the course folder, run `python projects/pre-call/course_cases.py batch`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
