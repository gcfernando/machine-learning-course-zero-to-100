# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-20"></a>

## 20 · Natural language processing

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does the phone label fail as an input for speech transcription? | A phone channel is a short category name. Check whether any actual message text exists before proposing language analysis. |
| Practice | The CSV stores email as a channel. What extra observation would make classification of email text possible? | A permitted message body linked to an opportunity and available at decision time, plus a suitable target. The string email by itself contains no message. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

[Return to the lesson](README.md#natural-language-processing)

<a id="answer-20-1"></a>

## 20.1 · Preserve text meaning before normalizing it

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When can text normalization discard useful information? | Lowercasing can be sensible for declared channel names. In free text, changing case can erase meaningful distinctions. |
| Practice | In a text miniature, compare “late” and “not late.” What could go wrong if preprocessing drops the word “not”? | Both inputs could map to the same representation despite opposite meanings. Check negation before choosing a normalization or stop-word rule. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-text-preprocessing/solutions/20-1.md).

[Return to the lesson](01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)

<a id="answer-20-2"></a>

## 20.2 · Fit a vocabulary on training documents

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why fit a vocabulary only on training documents? | A vocabulary learned from all dates can include future words. Fit it on training text, just as this project freezes its training channel list. |
| Practice | A word appears only in held-out messages. Should it influence the vocabulary used for training? | Fit the vocabulary on training documents. Handle unseen words using the saved representation’s documented rule. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-text-representation/solutions/20-2.md).

[Return to the lesson](02-text-representation/README.md#fit-a-vocabulary-on-training-documents)

<a id="answer-20-3"></a>

## 20.3 · Build a classical text baseline before adding scale

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would you need before comparing a text classifier with the two-feature model? | A text model needs documents attached to opportunities and available before prediction. First measure the two-feature tabular baseline. |
| Practice | How would you test whether a bag-of-words baseline misses negation before adopting a larger model? | Compare predictions on paired miniature messages such as “late” and “not late,” and inspect the active vocabulary. Evaluate any revised features on separate labeled documents. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-classical-methods/solutions/20-3.md).

[Return to the lesson](03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)

<a id="answer-20-4"></a>

## 20.4 · Trace attention with and without a future mask

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a future mask rescue a transcript recorded after prediction time? | A language representation of the current event cannot include a transcript created after the call. A future mask cannot fix late source data. |
| Practice | In a causal language model processing “will call tomorrow,” may the representation at “will” attend to “tomorrow”? | A future mask should block that position at “will.” An unmasked bidirectional encoder answers a different representation task. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-neural-and-transformer-nlp/solutions/20-4.md).

[Return to the lesson](04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)

<a id="answer-20-5"></a>

## 20.5 · Specify the output contract of a language task

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would a text-extraction response differ from the current API response? | Subscription is a scalar probability. Translation, text generation and span extraction each need a different definition of a successful response. |
| Practice | Would an endpoint returning one subscription probability be sufficient for a task that extracts names from a message? | No. Extraction needs labeled spans, boundaries and a coordinate convention for the text. A scalar probability cannot identify the names. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-core-tasks/solutions/20-5.md).

[Return to the lesson](05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)

<a id="answer-20-6"></a>

## 20.6 · Score complete entity spans separately from tokens

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What annotations are required for entity-span evaluation? | Entity evaluation requires the original text plus labeled span boundaries. The two word-like channel categories provide neither. |
| Practice | A reference entity spans “North Road” but the model returns only “Road.” How does exact-span evaluation treat it? | The predicted span is incorrect and the reference span was missed. Some individual tokens can still have correct labels. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-evaluation/solutions/20-6.md).

[Return to the lesson](06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens)

<a id="answer-20-6-1"></a>

## 20.6.1 · Keep documents disjoint and align subwords to characters

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which unit should be kept together when assessing a span extractor on new documents? | Keep the entire document together. Track subword offsets in the original text so that predicted and actual entity spans can be compared on the same characters. |
| Practice | One message is tokenized into ten overlapping chunks. How should those chunks be split across training and evaluation? | Keep the complete document in one partition and preserve the map from subwords back to its original character offsets. |

**Interpretation.** To assess entity extraction keep whole documents together, much as paired calls stay with their customer. Subwords need offsets into the original text.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-evaluation/solutions/20-6-1.md).

[Return to the lesson](06-evaluation/01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)

<a id="answer-20-7"></a>

## 20.7 · Inspect the sampling contract before a speech model

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which two properties should you verify before interpreting a speech signal? | A phone call record gives no sampling rate or waveform. Verify both before attempting to turn a recording into model inputs. |
| Practice | An audio clip has 8,000 samples. Can you infer its duration from that count alone? | You also need the sample rate. At an illustrative 8,000 Hz it lasts one second, and at 16,000 Hz it lasts half a second. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-speech-and-audio/solutions/20-7.md).

[Return to the lesson](07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)

<a id="answer-20-8"></a>

## 20.8 · Choose a library by its task and artifact contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What language-processing artifacts would need to accompany a saved text model? | A saved tokenizer and vocabulary are part of a text model's serving contract, just as the channel order is part of this tabular artifact. |
| Practice | Two libraries assign different token IDs to the same text. Which files need to accompany the trained text model? | Keep the matching tokenizer, vocabulary, normalization configuration and model weights. Test a known string through the full saved pipeline. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-libraries/solutions/20-8.md).

[Return to the lesson](08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract)
