# Neural chapter review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Twenty-three numbered teaching units have local visuals, runnable PyTorch code, separate practical tasks, answers and retries. All 23 full example commands executed in the CPU environment. runs.json records source hashes and observed outputs. check_answers.py verifies fresh forward/activation calculations, autograd gradients, loss interfaces, normalization, dropout expectations, micro-batch gradient weighting, convolution, recurrent shapes, attention visibility, reconstruction, graph aggregation and category embeddings.

The actual training_run.py fits a seed-fixed tiny batch under a prespecified epoch budget, logs finite gradients and development errors, selects a development checkpoint, writes a versioned numeric artifact and verifies exact output parity after reloading. The report in evidence/training-run.json records seed, dtype, device, source and artifact fingerprints, probe inputs, predictions and observed intermediate values. No final-test outcomes are opened.

The author performed tutor, Python, figure and page checks. All 23 figures were inspected on the full figure-review.png contact sheet. This is a shared author review. The hand-computed recurrent retry was corrected after an actual numerical check found the rounded value should be approximately 0.901845.

Native TensorFlow/JAX/Flax/Lightning, CUDA, mixed-precision and compilation runs remain pending. Their interfaces and tradeoffs are introduced with executed CPU alternatives. Named landmark CNNs and advanced sequence/tabular architectures have introductory explanations; complete domain-scale fits and performance claims require their specialization environments. Independent learner review, narrow-screen rendering and PDF integration remain pending. The graph example makes the split boundary explicit without claiming evaluation of a real network.

The installed build dependencies reside in a temporary workspace directory, while the README gives learner-facing virtual-environment commands. The tiny tensor examples use no pretrained model or mandatory service.
