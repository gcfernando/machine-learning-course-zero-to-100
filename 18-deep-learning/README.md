<!-- node-id: 18; role: chapter -->
# Deep learning
<!-- learning-navigation: start 18 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 1 of 24 in this chapter**
> 📍 Course step 317 of 579 · Current chapter overview 18
>
> **[Next → 18.1 Read a weighted input](01-neural-network-fundamentals/README.md#read-a-weighted-input)**
>
> [← Previous · 17.5 Plan abstention, robustness and resource evidence](../17-responsible-ai-fairness-privacy-and-security/05-safety/README.md#plan-abstention-robustness-and-resource-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 18 top -->

> [!NOTE]
> What changes when a small network learns, and can you reproduce its saved prediction? This chapter begins with a weighted sum and a manually checked gradient. Complete Chapters 2, 9, 10 and 14 first. The core path covers neural fundamentals, framework interfaces, training, convolution and transfer. Sequence, representation, graph and tabular topics extend that foundation. Estimated study time is several sessions including fresh tasks.

## Use the recorded CPU environment

The examples ran with Python 3.12.10, PyTorch 2.6.0+cpu, NumPy 2.2.3 and Matplotlib 3.10.0 on Windows. Create a virtual environment and install PyTorch's pinned CPU build with `python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu`, then install NumPy 2.2.3 and Matplotlib 3.10.0 from your normal package source. Run `python -c "import torch; print(torch.__version__)"` using that same interpreter. The demonstrations use tiny local tensors and no pretrained model downloads.

A tensor carries shape, numerical type and device. Work through every new shape before using a larger model. The first hand calculation uses x=3, weight=2 and bias=1, producing seven. Later a target five supplies a squared loss and a gradient. Interpret activations, loss, gradient and predictions by their separate meanings.

## Topic route

1. [Neural fundamentals](01-neural-network-fundamentals/README.md)
2. [Framework and batch interface](02-deep-learning-frameworks/README.md)
3. [Training and checkpointing](03-training-deep-networks/README.md)
4. [Convolution](04-convolutional-neural-networks-cnns/README.md)
5. [Sequences and attention](05-sequence-models/README.md)
6. [Representation bottlenecks](06-autoencoders-and-representation-learning/README.md)
7. [Graphs and split boundaries](07-graph-neural-networks-gnns-specialized/README.md)
8. [Transfer and freezing](08-transfer-learning-and-fine-tuning/README.md)
9. [Categorical embeddings in tables](09-deep-learning-for-tabular-data-specialized/README.md)

## Run, inspect and reload one trained model

Run `python 18-deep-learning/training_run.py` from the course root. It fixes a seed and three scalar training pairs from the rule two times input plus one. Two separate development pairs choose the best checkpoint from the fixed 120-epoch budget. The final test stays outside this procedure. The program logs finite gradient norms, training MSE and development MAE, then writes a numeric JSON state with a version and digest. A new nn.Linear instance loads the saved numbers and produces exactly matching outputs in float64 evaluation mode.

[The actual training report](evidence/training-run.json) records the source fingerprint, selected error and parity checks. Gradient recording and evaluation mode are separate settings. Disabling recording does not disable dropout. A deployment needs a trusted artifact reference established outside the loaded file.

## Chapter checkpoint

Manually compute a tiny forward pass and one gradient, compare autograd with finite differences, and verify loss shape/dtype conventions. Fit the declared tiny batch, inspect the logged path, choose a checkpoint from development evidence and prove reload parity. For a fresh retry, change only a new prediction input and compare the saved state without refitting. Explain which transformations, modes and versions the prediction requires.

[Sources](sources.md) · [Verification and scope](review.md) · [Course home](../README.md)
<!-- learning-navigation: start 18 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 1 of 24 in this chapter**
> 📍 Course step 317 of 579 · Current chapter overview 18
>
> **[Next → 18.1 Read a weighted input](01-neural-network-fundamentals/README.md#read-a-weighted-input)**
>
> [← Previous · 17.5 Plan abstention, robustness and resource evidence](../17-responsible-ai-fairness-privacy-and-security/05-safety/README.md#plan-abstention-robustness-and-resource-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 18 bottom -->
