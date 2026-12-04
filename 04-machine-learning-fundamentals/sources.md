# Chapter 04 sources and review scope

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

Sources were accessed on 2026-12-03. The examples, diagrams, exercises and wording are original. All data are synthetic local fixtures, with permitted reuse and modification for this course. No third-party image is included. Code runs offline with Python 3.12.10 and the standard library.

| Source ID | Author or organization | Version and supported units |
|---|---|---|
| FUND-CURR31 | Supplied course curriculum | Version 3.1, Chapter 4. Controls all eleven numbered units and advanced-depth inventory. [Local curriculum](../docs/reference/curriculum.md#4-machine-learning-fundamentals) |
| FUND-LEAK16 | scikit-learn developers | 1.6.1 common pitfalls. Supports 4.4.1 and 4.5 on consistent transformation, fitting within training data and keeping held-out information outside workflow choices. [Documentation](https://scikit-learn.org/1.6/common_pitfalls.html) |
| FUND-BV16 | scikit-learn developers | 1.6.1 bias–variance example. Supports 4.4.2 on squared-error bias, variance and noise components across repeated fitting samples. [Example](https://scikit-learn.org/1.6/auto_examples/ensemble/plot_bias_variance.html) |
| FUND-DD19 | Mikhail Belkin, Daniel Hsu, Siyuan Ma and Soumik Mandal | arXiv 1812.11118, v2 dated 2019-09-10. Abstract and bibliographic record read. Supports the bounded introduction of double descent in 4.4.2. [Paper record](https://arxiv.org/abs/1812.11118v2) |
| FUND-INTRO14 | Shai Shalev-Shwartz and Shai Ben-David | Cambridge University Press, 2014 introduction. Summary read. Supports learning as converting training experience into a program for a task in 4.1. [Publisher introduction](https://www.cambridge.org/core/books/abs/understanding-machine-learning/introduction/0C07FC68BDEEB21717C39DFC2B5644AB) |

## Access limitations and advanced depth

The full author-hosted Understanding Machine Learning PDF and scikit-learn supervised-learning index failed to open in the browser tool. Search exposed the textbook's table of contents and introductory publisher summary. They were not used as evidence of reading the complete book. No textbook pages or third-party assets were copied into the repository.

The PAC, VC, sample-complexity, identifiability and consistency material in 4.4.3 and 4.4.5 is a prerequisite bridge to the supplied curriculum's later theoretical treatment. The worked two-point enumeration, grid calculation and risk comparisons are verified locally. Full theorem derivations and formal proofs are advanced follow-on depth and remain pending for the course's theory lessons. The double-descent paragraph identifies reported behavior without claiming this chapter reproduced the paper's experiments. The chapter's memorizer/trend example demonstrates a concrete generalization distinction; it does not estimate a bias–variance decomposition.

## Fixed fixtures and information boundaries

[evidence/fixtures.json](evidence/fixtures.json) stores each worked/quiz/retry source and its expected output. The same values appear in diagrams and prose. Examples use no randomness. Exact checks are used except for displaying the stated probability calculation to three decimal places. Times are minutes, count errors are reports or items as labeled, and action risks are points under a declared cost table.

For cutoff selection, the fitting rows and candidate family are fixed before opening the declared evaluation rows. The synthetic doubling rule is declared before inspecting the new-case outcome. The workflow examples fit the replacement using training values alone and print that saved value again after application. The 4.5.1 capacity and ID tie rule are declared before any outcome-based policy check. These fixtures teach the boundary contract. They provide no estimate of real deployment quality.
