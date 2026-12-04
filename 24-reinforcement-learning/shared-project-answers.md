# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-24"></a>

## 24 · Reinforcement Learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does an observed channel outcome fail to tell you the effect of changing the channel? | A decision-maker might ask what would happen if a different channel had been chosen. The log shows only the observed channel. |
| Practice | The call table records one actual channel per opportunity. What is missing for directly comparing rewards from every possible channel choice? | The rewards for actions not taken are unobserved. Policy comparison needs a valid logging or experimental design and appropriate support. |

**Project check.** The output includes `count1_phone` = `0`.

[Return to the lesson](README.md#reinforcement-learning)

<a id="answer-24-1"></a>

## 24.1 · Key Concepts

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does the demo's retrospective utility differ from an intervention reward? | Define the action and reward explicitly. This course's retrospective contact utility is a scoring rule, not evidence that the action changed behavior. |
| Practice | In a miniature contact policy, identify a possible state, action and delayed reward. | A state can summarize earlier contact history, an action can choose a channel, and a later tracked outcome can contribute to a declared reward. The reward definition must match the objective. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-key-concepts/solutions/24-1.md).

[Return to the lesson](01-key-concepts/README.md#key-concepts)

<a id="answer-24-2"></a>

## 24.2 · Mathematical Framework

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which transition information is absent from two successive call rows? | A transition model needs state, action and next state. Two rows from a customer do not identify how an intervention caused the transition. |
| Practice | For illustrative rewards 2 now and 4 one step later with discount 0.5, find the two-step return. | The return is 2 + 0.5 × 4 = 4 reward units. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-mathematical-framework/solutions/24-2.md).

[Return to the lesson](02-mathematical-framework/README.md#mathematical-framework)

<a id="answer-24-3"></a>

## 24.3 · Dynamic Programming (Known Model)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would a dynamic-programming policy need that the call table lacks? | Planning by dynamic programming needs known transition and reward tables. The CSV's missing channel choices leave those tables unidentified. |
| Practice | A known toy transition produces reward 1 and leads certainly to a state worth 6. With discount 0.5, what is the one-step backed-up value? | It is 1 + 0.5 × 6 = 4. A stochastic transition would require an expectation over next states. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-dynamic-programming-known-model/solutions/24-3.md).

[Return to the lesson](03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)

<a id="answer-24-4"></a>

## 24.4 · Model-Free Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can incomplete action coverage limit model-free learning? | Learning from experience still requires evidence of the actions tried. No observed phone examples at one contact leave a coverage gap. |
| Practice | How can a model-free update use one observed contact trajectory without a table of transition probabilities? | Use sampled states, actions and rewards to update a value estimate or policy. Evaluation still needs representative trajectories and support for the relevant actions. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-model-free-methods/solutions/24-4.md).

[Return to the lesson](04-model-free-methods/README.md#model-free-methods)

<a id="answer-24-4-1"></a>

## 24.4.1 · Value-Based Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a subscription probability differ from an action-value? | An action-value estimates a future return under an action. A subscription probability cannot become that return without a reward and dynamics. |
| Practice | A toy action value is 2 and its learning target is 5. With update rate 0.2, find the new value. | Move one fifth of the distance: 2 + 0.2 × (5 − 2) = 2.6. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-model-free-methods/solutions/24-4-1.md).

[Return to the lesson](04-model-free-methods/01-value-based-methods.md#value-based-methods)

<a id="answer-24-4-2"></a>

## 24.4.2 · Policy-Based Methods (Policy Optimization)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which missing field prevents a direct policy-gradient calculation from these logs? | A policy-gradient estimate needs the probability of the sampled action. The pre-call table does not log those selection probabilities. |
| Practice | A sampled action produces a better return than its baseline. In a simple policy-gradient update, what happens to that action’s relative probability? | The positive advantage pushes the policy toward that sampled action in that state, subject to the model parameterization and other terms in the objective. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-model-free-methods/solutions/24-4-2.md).

[Return to the lesson](04-model-free-methods/02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)

<a id="answer-24-4-3"></a>

## 24.4.3 · Actor–Critic Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which two roles need distinct training evidence in an actor–critic model? | The actor needs a signal about how proposed actions change expected return; the critic needs evidence about rewards and subsequent states. The binary subscription label on the observed channel alone supplies neither comparison. |
| Practice | What are the distinct roles of actor and critic in a contact-policy miniature? | The actor chooses or proposes actions. The critic estimates value and supplies an advantage or related learning signal for improving the actor. |

**Interpretation.** An actor proposes an action while a critic estimates its return. Probability prediction loss alone cannot train both roles from these observations.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-model-free-methods/solutions/24-4-3.md).

[Return to the lesson](04-model-free-methods/03-actor-critic-methods.md#actorcritic-methods)

<a id="answer-24-4-4"></a>

## 24.4.4 · Verify a Tabular RL Experiment

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which histories would you reserve when evaluating a learned sequential policy? | Separate random seeds, training episodes and evaluation episodes in the miniature. Repeated customer calls illustrate why held-out identity also matters. |
| Practice | A tabular policy improves in one training run. Which test distinguishes implementation correctness from a lucky trajectory? | Check a small environment with known transitions or expected updates, then evaluate the frozen policy across independent seeds or episodes. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-model-free-methods/solutions/24-4-4.md).

[Return to the lesson](04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)

<a id="answer-24-5"></a>

## 24.5 · Model-Based Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can't the label generator automatically serve as an intervention simulator? | A learned simulator needs evidence about transitions after actions. The subscription generator defines labels without modeling intervention effects. |
| Practice | A simulated contact policy performs well using an estimated customer-transition model. What separate source of error should you test? | Check the transition and reward model on held-out evidence. Planning can exploit errors in the simulator even when simulated return is high. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-model-based-methods/solutions/24-5.md).

[Return to the lesson](05-model-based-methods/README.md#model-based-methods)

<a id="answer-24-6"></a>

## 24.6 · Advanced Topics (Optional)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a larger bootstrap supply evidence for an unobserved action? | More resamples can stabilize uncertainty calculations, but cannot create evidence for channels never tried at a given count. |
| Practice | Why can a long-horizon outcome complicate attribution of reward to a single contact action? | Later actions and changing customer state also influence outcomes. Define the horizon, discounting and observable action history. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-advanced-topics-optional/solutions/24-6.md).

[Return to the lesson](06-advanced-topics-optional/README.md#advanced-topics-optional)

<a id="answer-24-6-1"></a>

## 24.6.1 · Evaluate a Policy From Logged Data

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What two requirements does this log fail for the proposed off-policy comparison? | Off-policy evaluation needs logged action propensities and adequate overlap. Both are missing for the proposed channel comparison here. |
| Practice | A logged action had probability 0.25, while a candidate policy would choose it with probability 0.5. What is its one-step importance ratio? | The ratio is 0.5/0.25 = 2. Large or unsupported ratios can make estimates unstable or impossible. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-advanced-topics-optional/solutions/24-6-1.md).

[Return to the lesson](06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)

<a id="answer-24-7"></a>

## 24.7 · Applications and Tools

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What contract fields would a sequential decision system need beyond the current query? | A real sequential decision client would need a defined state, action and reward record. The demo's single request has a narrower contract. |
| Practice | Would the static pre-call CSV alone provide a complete interactive training environment? | No. An environment also needs a defined state transition, reward, episode termination and assumptions about how actions affect future states. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-applications-and-tools/solutions/24-7.md).

[Return to the lesson](07-applications-and-tools/README.md#applications-and-tools)
