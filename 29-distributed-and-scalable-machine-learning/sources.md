# Chapter29 sources

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Opened2026-12-03. CPU code uses Python3.12.10 on Windows. The simulated collectives and checkpoints are original fixtures and do not claim a multi-node deployment.

- [PyTorch distributed communication](https://docs.pytorch.org/docs/2.15/distributed.html). 29.2–29.2.2. Collective operations,participants and synchronization context. Live docs identified2.15;the code uses a local mathematical simulation.
- [PyTorch FSDP](https://docs.pytorch.org/docs/2.15/fsdp.html). 29.2.1. Sharding model state and communication/memory trade-offs.
- [Dask arrays](https://docs.dask.org/en/stable/array.html). 29.1. Chunked computation and scheduling context.
- [Python3.12 tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html). 29.2.4 and29.4. Python allocation tracing and its scope.

Throughput examples label ideal arithmetic separately from observed benchmark measurements. Exact speed and memory values depend on machine,load and implementation. No cloud account,paid capacity or GPU is required.
