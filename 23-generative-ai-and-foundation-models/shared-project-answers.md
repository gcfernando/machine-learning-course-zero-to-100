# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-23"></a>

## 23 · Generative AI and Foundation Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could a fluent statement about a call be unsupported by its record? | A colleague asks a model to explain a call. Separate facts supplied by the record from sentences a generator could plausibly invent. |
| Practice | A generated explanation says the call has a 70% chance, but the verified response says 33%. Which figure should reach the user? | Use the numerical result from the frozen scorer. Ground any generated explanation in that response and check that its number and units match. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

[Return to the lesson](README.md#generative-ai-and-foundation-models)

<a id="answer-23-1"></a>

## 23.1 · Generative Modeling Foundations

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does generating tokens differ from returning the seven-day subscription probability? | Generating a sequence samples successive choices. The call predictor returns one probability for a defined event and generates no text. |
| Practice | Would generating plausible call histories establish that a predictive model performs well on real customers? | No. Generated samples reflect assumptions of their generator. Assess performance using appropriate independent observations and explicitly label synthetic examples. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-generative-modeling-foundations/solutions/23-1.md).

[Return to the lesson](01-generative-modeling-foundations/README.md#generative-modeling-foundations)

<a id="answer-23-2"></a>

## 23.2 · Large Language Models (LLMs)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What input is missing for language-model pretraining on conversations? | A language model needs tokens and a vocabulary. The call file supplies typed fields and offers no corpus of customer speech. |
| Practice | Can a language model answer the live model version reliably from the word “email” alone? | No. It needs the actual response or a trusted current artifact record to identify the version for that request. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-large-language-models-llms/solutions/23-2.md).

[Return to the lesson](02-large-language-models-llms/README.md#large-language-models-llms)

<a id="answer-23-2-1"></a>

## 23.2.1 · Architecture and Pre-Training

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is an attention mask relevant to a next-token pretraining target? | A causal attention mask keeps each position from reading the token it is being trained to predict or later tokens. In the call task a corresponding time check excludes duration, which arrives after prediction. |
| Practice | When pretraining a next-token model on a sequence, what plays the role of the target at each position? | The next observed token supplies the training target. Future tokens must be hidden from the prefix being used to predict it. |

**Interpretation.** Pretraining a next-token model shifts the text target one position ahead and masks the future. The analogous call boundary excludes post-call duration.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-large-language-models-llms/solutions/23-2-1.md).

[Return to the lesson](02-large-language-models-llms/01-architecture-and-pre-training.md#architecture-and-pre-training)

<a id="answer-23-2-2"></a>

## 23.2.2 · Post-Training and Alignment

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What feedback would post-training on ranked responses require? | Preference-based post-training needs comparisons or feedback. A yes-or-no subscription flag is not a preference ranking over responses. |
| Practice | A model starts following a requested output format more consistently after post-training. What separate check still matters for the call application? | Verify factual values against the saved scorer. Better instruction-following does not establish numerical correctness. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-large-language-models-llms/solutions/23-2-2.md).

[Return to the lesson](02-large-language-models-llms/02-post-training-and-alignment.md#post-training-and-alignment)

<a id="answer-23-2-3"></a>

## 23.2.3 · Inference and Decoding

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would changing sampling temperature change the frozen browser percentage? | Sampling temperature changes token choices in a generator. It has no role in the deterministic conversion of a saved call score to a percentage. |
| Practice | Two decoded explanations use different wording for the same call. Which response properties must stay consistent? | The quoted prediction, decision, input units and model version must match the source response. Sampling variability may affect wording. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-large-language-models-llms/solutions/23-2-3.md).

[Return to the lesson](02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding)

<a id="answer-23-3"></a>

## 23.3 · Adapting Foundation Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why version an adapted model separately? | Adapting a model creates a new version whose capabilities need evaluation. Keep the approved call artifact available for a matched comparison. |
| Practice | You need a model to describe today’s saved artifact accurately. What would change sooner: retrieving its version or updating language-model weights? | Retrieving a trusted artifact record can supply the current version at request time. Weight updates require new training and still need factual evaluation. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3.md).

[Return to the lesson](03-adapting-foundation-models/README.md#adapting-foundation-models)

<a id="answer-23-3-1"></a>

## 23.3.1 · Prompt Engineering

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why validate a request even when its prompt quoted the correct field names? | Use the exact field names and units in a request template. A clear prompt alone cannot enforce the server's input contract. |
| Practice | Write the essential instruction for generating a sentence from a verified probability and decision. | Ask the system to quote the supplied probability as a percentage and state the supplied decision. Verify the resulting number against the original response. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-1.md).

[Return to the lesson](03-adapting-foundation-models/01-prompt-engineering.md#prompt-engineering)

<a id="answer-23-3-2"></a>

## 23.3.2 · Fine-Tuning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which customers should be excluded from a fine-tuning set? | Fine-tuning must exclude the customers used to evaluate the adapted model. Decide on the split before making training examples. |
| Practice | Should changing the approved subscription model version require fine-tuning a language model solely to repeat that version? | Supply the current version from the trusted response. Use fine-tuning for a demonstrated behavioral need and evaluate it separately. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-2.md).

[Return to the lesson](03-adapting-foundation-models/02-fine-tuning.md#fine-tuning)

<a id="answer-23-3-3"></a>

## 23.3.3 · Retrieval-Augmented Generation (RAG)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can a generated statement about a channel be grounded in the local data? | Retrieve the event by call ID and check the returned fields before formulating a sentence about its channel. |
| Practice | A retrieved passage describes a retired model while the live scorer returns a newer version. What should a grounded answer do? | Check provenance and version. Use the record matching the request or state that the available passage cannot substantiate the claim. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-3.md).

[Return to the lesson](03-adapting-foundation-models/03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)

<a id="answer-23-3-4"></a>

## 23.3.4 · Agents and Tool Use

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which checks should happen before a proposed tool call is executed? | A tool should receive only the fields it accepts. Validate a proposed argument object before allowing a request to reach the scorer. |
| Practice | A tool-using assistant must explain a prediction. What is the minimum useful operation for retrieving that prediction? | A narrowly defined scoring or read operation using validated inputs and the approved model. Return the actual result to the explanation step. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-4.md).

[Return to the lesson](03-adapting-foundation-models/04-agents-and-tool-use.md#agents-and-tool-use)

<a id="answer-23-3-5"></a>

## 23.3.5 · Verify Grounded Answers and Tool Trajectories

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why check a retrieved event as well as a proposed tool's arguments? | Check a claimed channel against the retrieved event and check the tool arguments separately. A fluent final sentence can still cite the wrong call. |
| Practice | A generated answer cites the right file but quotes a probability absent from it. What must a verification step check? | Check the specific claim against the retrieved value and the actual tool response. A correct filename alone does not substantiate a number. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-5.md).

[Return to the lesson](03-adapting-foundation-models/05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)

<a id="answer-23-3-6"></a>

## 23.3.6 · Connect a Lesson Tool Through Model Context Protocol

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does discovering a tool authorize its use? | No. Discovery tells the host which names and argument shapes the server advertises. The host must authorize the action, and the receiving service must still validate its arguments. |
| Practice | What should a learner check when a lesson tool is called through an MCP interface instead of directly? | Compare its declared input schema, validated arguments, returned content and errors with the direct operation. Keep the tool’s permissions within the intended task. |

**Interpretation.** Advertised tool schemas help construct requests. Authorization and server-side validation are separate from discovery.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-adapting-foundation-models/solutions/23-3-6.md).

[Return to the lesson](03-adapting-foundation-models/06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)

<a id="answer-23-4"></a>

## 23.4 · Multimodal Foundation Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would a multimodal explanation of the caller's speech need? | A claim about what the caller said needs audio or a transcript. The word phone does not establish access to either modality. |
| Practice | A request includes the channel name phone. Is that enough to ask a multimodal model what was said? | No. Speech understanding requires permitted audio or a transcript. A channel category is neither. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-multimodal-foundation-models/solutions/23-4.md).

[Return to the lesson](04-multimodal-foundation-models/README.md#multimodal-foundation-models)

<a id="answer-23-5"></a>

## 23.5 · Evaluating Generative Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would you compare with the generated answer to evaluate its factual accuracy? | Evaluate a generated answer against the exact event record and the user's question. A correct call prediction does not certify the factual wording. |
| Practice | How would you score a generated explanation that is readable but swaps the recommended action? | Evaluate factual agreement and readability separately. An incorrect action fails the factual check regardless of fluent wording. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-evaluating-generative-models/solutions/23-5.md).

[Return to the lesson](05-evaluating-generative-models/README.md#evaluating-generative-models)

<a id="answer-23-6"></a>

## 23.6 · Other Generative Model Families

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why define the generated object before choosing a generative family? | A generative model must specify what it generates. A vector of channel indicators is an input representation, not a synthetic customer conversation. |
| Practice | A generator creates visually diverse examples that omit rare cases. Which two properties should you evaluate separately? | Assess quality within generated cases and coverage of the intended distribution. Diversity among common examples can coexist with missing rare cases. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-other-generative-model-families/solutions/23-6.md).

[Return to the lesson](06-other-generative-model-families/README.md#other-generative-model-families)

<a id="answer-23-6-1"></a>

## 23.6.1 · Introduce Energy-Based Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a raw energy value be displayed as a probability? | An energy score orders possibilities; turning scores into probabilities requires normalization over a declared outcome space. |
| Practice | A model assigns a lower energy to candidate A than B. Does that alone give A’s normalized probability? | It indicates a preference under the given energy convention. A normalized probability also needs the distribution’s normalization over possible candidates. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-other-generative-model-families/solutions/23-6-1.md).

[Return to the lesson](06-other-generative-model-families/01-introduce-energy-based-models.md#introduce-energy-based-models)

<a id="answer-23-7"></a>

## 23.7 · LLM Engineering and Operations (LLMOps)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which saved items let an engineer reproduce a generated-system check? | Keep model versions, request contracts and evaluation fixtures together. A local deterministic response makes a reproducible operations check. |
| Practice | Generated explanations change after a deployment. Which versions belong in a reproducibility record? | Record the language model, prompt, retrieval source or index, decoding settings, tools and the underlying subscription-model response. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-llm-engineering-and-operations-llmops/solutions/23-7.md).

[Return to the lesson](07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)

<a id="answer-23-8"></a>

## 23.8 · Risks and Responsible Use

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the seven-day label justify a generated claim about why a customer acted? | Constrain generated explanations to recorded, necessary fields. A call outcome alone provides no evidence about the customer's motives. |
| Practice | A generated sentence claims the customer will definitely subscribe. How should it describe the demo result instead? | Report the actual estimated chance, distinguish the recommendation from the eventual outcome, and identify the synthetic learning setting. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-risks-and-responsible-use/solutions/23-8.md).

[Return to the lesson](08-risks-and-responsible-use/README.md#risks-and-responsible-use)
