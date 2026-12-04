# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-18"></a>

## 18 · Deep learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could you justify replacing the two-feature model with a neural network? | A small neural network is one candidate for the two inputs. Check its held-out predictions before adding its complexity to serving. |
| Practice | Would adding hidden layers distinguish two email calls with exactly the same count and opposite labels? | With identical available inputs a fixed network gives the same inference result. More layers cannot recover missing distinguishing information. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

[Return to the lesson](README.md#deep-learning)

<a id="answer-18-1"></a>

## 18.1 · Read a weighted input

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which numeric value is actually multiplied by the fitted count weight? | A weighted input multiplies a fitted weight by a number in the model's training units. The count enters after standardization. |
| Practice | In a miniature neuron, a count input of 3 has weight 0.5 and bias −1. What value enters the activation? | The weighted input is 3 × 0.5 − 1 = 0.5. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.md).

[Return to the lesson](01-neural-network-fundamentals/README.md#read-a-weighted-input)

<a id="answer-18-1-1"></a>

## 18.1.1 · Compose two layers with an activation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information does the second layer need from the first? | A hidden layer constructs a new representation from the scaled count and indicators. The next layer consumes those values in a fixed order. |
| Practice | A first layer outputs −2. A ReLU follows it and a second layer computes 3h + 1. Find the final value. | ReLU maps −2 to h = 0. The second layer returns 1. Without the activation it would return −5. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.1.md).

[Return to the lesson](01-neural-network-fundamentals/01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)

<a id="answer-18-1-2"></a>

## 18.1.2 · Compare activations at a stated input

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why check an activation on both sides of a bend? | A nonlinear activation changes both the output and how a training correction travels backward. Evaluate the example on each side of its bend. |
| Practice | At input zero, what do ReLU and sigmoid output, and which might represent a binary probability? | ReLU returns zero and sigmoid returns 0.5. Sigmoid maps a real score into the probability range. Calibration still needs empirical checking. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.2.md).

[Return to the lesson](01-neural-network-fundamentals/02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)

<a id="answer-18-1-3"></a>

## 18.1.3 · Follow a gradient through a computation graph

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How might a flat activation affect an earlier weight update? | Follow the dependence of loss on an upstream weight. A flat activation can block the update even when the probability is wrong. |
| Practice | For a miniature graph h = 2w and L = h², find the derivative of L with respect to w at w = 1. | At w = 1, h = 2. Multiply dL/dh = 4 by dh/dw = 2 to get 8. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.3.md).

[Return to the lesson](01-neural-network-fundamentals/03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)

<a id="answer-18-1-4"></a>

## 18.1.4 · Match logits and targets to the loss interface

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What mismatch can arise between a binary loss and its input scores? | Binary subscription is one event, so declare whether the loss receives a raw score or a probability before passing it the target. |
| Practice | A binary loss accepts raw logits and applies the sigmoid internally. Should its input already be a sigmoid probability? | Pass the raw logit and the expected binary target format. Applying sigmoid twice changes the computation. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.4.md).

[Return to the lesson](01-neural-network-fundamentals/04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)

<a id="answer-18-1-5"></a>

## 18.1.5 · Check one update three ways

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which three computations can check a proposed training update? | Compare a hand derivative, a small numerical perturbation and a program update on the same initial value. |
| Practice | With scalar loss w², w = 1 and learning rate 0.1, what updated weight should manual reasoning and automatic differentiation agree on? | The gradient is 2. One descent step gives 1 − 0.1 × 2 = 0.8. A centered finite difference should approximate the same gradient. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-neural-network-fundamentals/solutions/18.1.5.md).

[Return to the lesson](01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways)

<a id="answer-18-2"></a>

## 18.2 · Read a batch and its device

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does one row of a four-call batch represent? | One row is one opportunity, with its own standardized count and ordered channel indicators. Four rows form a batch of four separate inputs. |
| Practice | Four prepared calls each have three numerical inputs. What shape should a row-major batch have? | Four rows by three columns. Verify feature order, dtype and device agree with the model. |

**Interpretation.** Four calls can be evaluated together if they share the same feature order. Changing device does not redefine a row.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-deep-learning-frameworks/solutions/18.2.md).

[Return to the lesson](02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)

<a id="answer-18-3"></a>

## 18.3 · Observe loss under repeated updates

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why compare held-out behavior even when repeated updates reduce training loss? | Repeating an update reuses the newly calculated parameter. Track held-out error to distinguish memorization from useful progress. |
| Practice | The training loss falls on six successive updates. Which extra curve tells you whether the learned rule is improving on new callers? | Measure the same loss on a held-out development cohort after each update or epoch. Training loss alone only describes fitted examples. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.md).

[Return to the lesson](03-training-deep-networks/README.md#observe-loss-under-repeated-updates)

<a id="answer-18-3-1"></a>

## 18.3.1 · Set initialization scale from layer widths

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does layer width enter an initialization decision? | The width of a layer changes how many weighted inputs add together. Choose and record the initialization before comparing runs. |
| Practice | Why would you consider the number of incoming units when initializing a dense layer’s weights? | The variance of its weighted sum can grow with the number of inputs. A width-aware initialization helps keep activations and gradients on a usable scale. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.1.md).

[Return to the lesson](03-training-deep-networks/01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)

<a id="answer-18-3-2"></a>

## 18.3.2 · Name the dimensions used for normalization

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could batch normalization make independently served calls disagree with training behavior? | Normalizing across a batch can make a prediction depend on its companions. Verify an individual request against the training-time serving convention. |
| Practice | When normalizing a batch of four calls with three features each, what difference does the choice of axis make? | Per-feature normalization compares the four calls within each feature. Per-row normalization compares the three feature positions within a single call and has a different meaning. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.2.md).

[Return to the lesson](03-training-deep-networks/02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)

<a id="answer-18-3-3"></a>

## 18.3.3 · Distinguish dropout training and evaluation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which dropout behavior belongs in a deterministic serving path? | Random dropout masks belong to the stated training procedure. A frozen serving path needs deterministic evaluation behavior. |
| Practice | A neural candidate uses dropout during fitting. What mode should be used when checking repeatable saved-model predictions? | Use evaluation mode so ordinary dropout is disabled. Compare the same input before and after reload under identical inference settings. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.3.md).

[Return to the lesson](03-training-deep-networks/03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)

<a id="answer-18-3-4"></a>

## 18.3.4 · Accumulate the same gradient under a declared reduction

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When is averaging two batch means equal to averaging all calls? | Averaging two equal-sized batch means reproduces a four-call mean. Unequal final batches need weights proportional to their sizes. |
| Practice | Two microbatches contain one and three calls. How do you combine their mean gradients to recover the four-call mean? | Weight the means by 1/4 and 3/4. An unweighted average would give a single call the same influence as three. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.4.md).

[Return to the lesson](03-training-deep-networks/04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)

<a id="answer-18-3-5"></a>

## 18.3.5 · Check a tiny batch before scaling up

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a deterministic model perfectly classify these two email events? | Try fitting the two identical email inputs with opposite labels. Perfect deterministic classification on both is impossible with those fields. |
| Practice | Why try fitting a tiny, consistent batch before increasing neural network size? | A small batch can reveal target, gradient, shape or update errors cheaply. Deliberately conflicting labels for identical inputs limit how closely any deterministic model can fit. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.5.md).

[Return to the lesson](03-training-deep-networks/05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)

<a id="answer-18-3-6"></a>

## 18.3.6 · Prove a saved parameter set reloads correctly

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why verify probabilities instead of checking only reloaded dimensions? | Compare the actual probabilities before and after reload. Matching array shapes alone cannot detect swapped channel columns. |
| Practice | Name a reload check for a neural candidate that could catch a missing preprocessing step. | Run the same raw call through the full pre-save and reloaded inference paths in evaluation mode. Compare their outputs within an explicitly chosen numerical tolerance. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-training-deep-networks/solutions/18.3.6.md).

[Return to the lesson](03-training-deep-networks/06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)

<a id="answer-18-4"></a>

## 18.4 · Slide one shared filter across a signal

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which property of a signal is missing from two named tabular features? | A convolution needs meaningful neighboring positions. Two named tabular features supply neither a waveform nor an image grid. |
| Practice | For the sequence [1, 2, 4], apply the two-position filter [−1, 1] without padding. What do the outputs describe? | The sliding dot products are 1 and 2, the successive differences. Sliding a filter needs a meaningful order along the input axis. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-convolutional-neural-networks-cnns/solutions/18.4.md).

[Return to the lesson](04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)

<a id="answer-18-5"></a>

## 18.5 · Carry a state through ordered inputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why sort a customer's calls before proposing a recurrent input? | Order the customer's two calls by prediction time before proposing a recurrent input. The first call cannot see the second. |
| Practice | Why must two calls from a customer be ordered before a recurrent model processes them? | The hidden state after the first event becomes an input to the second. Reversing their order changes the information available at each prediction. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-sequence-models/solutions/18.5.md).

[Return to the lesson](05-sequence-models/README.md#carry-a-state-through-ordered-inputs)

<a id="answer-18-5-1"></a>

## 18.5.1 · Inspect a gated recurrent unit's shape

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What distinguishes a batch axis from a sequence axis? | Declare the batch, sequence and hidden-state dimensions. Independent calls in an ordinary batch are not a sequence for one customer. |
| Practice | A recurrent unit has hidden width 5. With four customer sequences in a batch, how many hidden values describe their states at one layer and time? | Four times five gives twenty hidden values, one five-component state per sequence. Library conventions may also include a layer or direction axis. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-sequence-models/solutions/18.5.1.md).

[Return to the lesson](05-sequence-models/01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)

<a id="answer-18-5-2"></a>

## 18.5.2 · Mask future positions before attention

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why mask later calls from an earlier representation? | Masking future inputs prevents a representation for an earlier call from seeing events that have yet to occur. |
| Practice | When making a prediction at the first event in a sequence, may attention use the customer’s later subscription outcome? | Mask future positions and remove unavailable outcome fields. A mask alone cannot repair a target already copied into an earlier input. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-sequence-models/solutions/18.5.2.md).

[Return to the lesson](05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

<a id="answer-18-6"></a>

## 18.6 · Inspect the information lost through a bottleneck

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which distinctions vanish when both email calls share one representation? | A bottleneck can discard distinctions. Test whether records you still need to distinguish map to the same representation. |
| Practice | An encoder maps three call features into one coordinate. How would you check whether the bottleneck discarded useful channel information? | Measure reconstruction by feature and evaluate a downstream task on held-out calls. The smaller coordinate count alone cannot show what survived. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-autoencoders-and-representation-learning/solutions/18.6.md).

[Return to the lesson](06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)

<a id="answer-18-7"></a>

## 18.7 · Aggregate a declared neighborhood

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which edge between call events has an observable justification? | A graph needs an explicit edge rule. Two events with the same customer form a defensible link; equal outcomes alone do not. |
| Practice | A graph joins call opportunities to customers. Which neighbors may contribute to a representation at a particular decision time? | Use only relationships and input values known by that time. Future calls and later labels must stay outside the aggregation. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-graph-neural-networks-gnns-specialized/solutions/18.7.md).

[Return to the lesson](07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood)

<a id="answer-18-7-1"></a>

## 18.7.1 · Separate graph structure from hidden labels

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can a graph accidentally move held-out information into training? | Edges between training and held-out customers can transfer label information. Build the graph under the intended prediction-time boundary. |
| Practice | A graph includes links between customers with the same future outcome. Could those edges leak labels even if the labels are hidden? | Yes. The way the edges were built already used the outcome. Reconstruct the graph using permitted information. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-graph-neural-networks-gnns-specialized/solutions/18.7.1.md).

[Return to the lesson](07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)

<a id="answer-18-8"></a>

## 18.8 · Freeze a feature extractor deliberately

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What do you need to know about a supposedly frozen extractor? | A frozen extractor still has a training history. Check which customers influenced its parameters before fitting a classifier on its outputs. |
| Practice | You freeze a feature extractor and train a new subscription head. Which parameters should differ after training? | The head’s trainable parameters can change. Check extractor weights and any mutable inference statistics under the selected mode. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-transfer-learning-and-fine-tuning/solutions/18.8.md).

[Return to the lesson](08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)

<a id="answer-18-9"></a>

## 18.9 · Represent a category without inventing order

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why use two indicators instead of assigning a numerical rank to phone and email? | Email and phone have names without a natural numerical order. Keep the saved indicator order intact from training to the browser. |
| Practice | Why use a learned category embedding for channels rather than assigning email the number 1 and phone the number 2? | An embedding can learn coordinates without imposing that arbitrary order. A two-category problem may be served more simply by the existing indicators. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](09-deep-learning-for-tabular-data-specialized/solutions/18.9.md).

[Return to the lesson](09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)
