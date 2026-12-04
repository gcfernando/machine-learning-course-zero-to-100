# Neural source record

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

Read 2026-12-03. The runnable environment is PyTorch 2.6.0+cpu. Current served API pages identify PyTorch 2.15. The shared interfaces used here were verified by actual CPU runs in the pinned environment. The older 2.6 API URLs were unavailable during this pass.

- [PyTorch automatic differentiation tutorial](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) supports gradient tracking, backward accumulation and disabling recording in 18.1.3–18.1.5.
- [CrossEntropyLoss API](https://docs.pytorch.org/docs/2.15/generated/torch.nn.CrossEntropyLoss.html) supports raw multiclass scores, class dimensions and integer index targets in 18.1.4.
- [BCEWithLogitsLoss API](https://docs.pytorch.org/docs/2.15/generated/torch.nn.BCEWithLogitsLoss.html) supports aligned floating binary targets and stable combined sigmoid/loss in 18.1.4.
- [Save/load tutorial](https://docs.pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html) supports state dictionaries and inference modes in 18.3.6. The course serializes the tiny state as numeric JSON with explicit shapes.
- Vaswani and colleagues, Attention Is All You Need, 2017, arXiv v7. Supports scaled dot-product attention, masking and the Transformer building blocks in 18.5.2. [Original paper](https://arxiv.org/abs/1706.03762)
- The [curriculum](../docs/reference/curriculum.md#18-deep-learning) fixes the source scope. Named architecture families have explanatory orientation and small native tensor alternatives, with deeper domain use in later specializations.

All tensor fixtures, models, diagrams and plots are original synthetic educational assets. No pretrained weights or third-party visual were reused.
