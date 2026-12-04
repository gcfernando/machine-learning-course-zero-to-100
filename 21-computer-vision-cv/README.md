<!-- node-id: 21; role: chapter -->
# Computer vision from pixels to deployment contracts
<!-- learning-navigation: start 21 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 21 · 1 of 14 in this chapter**
> 📍 Course step 361 of 579 · Current chapter overview 21
>
> **[Next → 21.1 Read pixels and channels before choosing features](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)**
>
> [← Previous · 20.8 Choose a library by its task and artifact contract](../20-natural-language-processing-nlp/08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 21 top -->

> [!NOTE]
> What does an image contain,and what output does the application need? Begin with the [array and table introduction](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/README.md),[split boundaries](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [loss/linear-algebra foundations](../02-mathematical-foundations/README.md). Every default demo uses synthetic arrays on CPU. Install numpy==2.2.3 and Pillow==11.1.0; pretrained downloads are optional later specialization work.

1. [Read image numbers](01-image-fundamentals/README.md)
2. [Preprocess and transform annotations](02-preprocessing/README.md)
3. [Choose and evaluate the task](03-vision-tasks/README.md)
4. [Understand sampled video and motion](04-video/README.md)
5. [Compare image/text representations](05-multimodal/README.md)
6. [Preserve the deployed input contract](06-deployment/README.md)

Thirteen instructional units have distinct examples,diagrams,code,practical tasks,keys and retries. Study estimate is four to six hours. At the chapter checkpoint,flip a box correctly,calculate IoU and Dice by hand,keep source scenes disjoint and verify a dtype/layout/preprocessing contract. Reattempt the fresh cases tomorrow,including an empty mask and tied similarities.

[Sources](sources.md) · [Review and scope](review.md) · [Home](../README.md)

## Advanced application evidence

[A fitted synthetic image classifier exports to ONNX,reloads onCPU,passes probability/label parity andinvalid-input recovery,andrecords measured latency.](edge-export-lab.md) The companion records exact dependencies,commands,outputs,practical tasks andremaining limits.
<!-- learning-navigation: start 21 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 21 · 1 of 14 in this chapter**
> 📍 Course step 361 of 579 · Current chapter overview 21
>
> **[Next → 21.1 Read pixels and channels before choosing features](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)**
>
> [← Previous · 20.8 Choose a library by its task and artifact contract](../20-natural-language-processing-nlp/08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-21) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 21 bottom -->
