# Chapter 20 sources and local NLP contracts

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

The sources below were opened and their relevant records or sections read on 2026-12-03. All example documents, code, diagrams and synthetic audio are original local fixtures. There are no personal recordings, borrowed datasets, mandatory account credentials or pretrained weight downloads in this batch.

| Source ID | Author or organization and version | Relevant units and claims |
|---|---|---|
| NLP-CURR31 | Supplied course curriculum 3.1 Chapter 20 | All nine numbered nodes, task inventory, exact-entity protocol and document/language evaluation requirements. [Curriculum](../docs/reference/curriculum.md#20-natural-language-processing-nlp) |
| NLP-TEXT16 | scikit-learn developers, 1.6.1 feature-extraction guide | 20.1–20.3. Training vocabulary, ignored unseen terms, n-grams, tokenizer/stop-word alignment and fitted TF-IDF conventions. [Text feature extraction](https://scikit-learn.org/1.6/modules/feature_extraction.html#text-feature-extraction) |
| NLP-UNICODE312 | Python Software Foundation, Python 3.12 unicodedata documentation | 20.1. Unicode character database and normalization interface. The live page reported 3.12.16; code was executed with 3.12.10. [Unicode documentation](https://docs.python.org/3.12/library/unicodedata.html) |
| NLP-CONLL03 | Erik F. Tjong Kim Sang and Fien De Meulder, 2003 | Paper introduction and data/evaluation sections read. Supports separate training/development/test resources and complete-entity evaluation in 20.6. This chapter uses its own exact character-span demonstration rather than reproducing the benchmark corpus. [CoNLL paper](https://aclanthology.org/W03-0419.pdf) |
| NLP-ATTENTION17 | Ashish Vaswani and colleagues, arXiv 1706.03762 v7 | Abstract and bibliographic record read. Supports the Transformer attention architecture introduction in 20.4. The explicit local attention/mask calculation is original. [Paper](https://arxiv.org/abs/1706.03762v7) |

## Fixtures, outputs and fitting boundaries

The fixture record captures actual scripts and their independent query changes. The run record stores actual Python commands, environment and source hashes. Vocabulary, IDF and classifiers fit only on the stated synthetic training documents. Query text does not change those fitting records. The multilingual slice example uses distinct source IDs and visible small denominators. Supplied correctness flags are diagnostic labels, not claimed predictions from a trained multilingual model.

NER uses half-open original-text character spans. The local protocol requires matching both boundaries and type; token BIO accuracy is a separate diagnostic. The subword example explicitly maps Ada/La/##ne pieces back to the original character interval. A task benchmark's actual special-token, malformed-tag and annotation conventions must be checked before scoring its data.

The attention example uses three declared vectors and an exact causal future mask. It contains no pretrained checkpoint. Synthetic audio uses 16,000 samples per second for 0.1 seconds and an explicitly selected in-domain frequency. FFT peak checks allow its ten-hertz frequency resolution. The Unicode example prints escapes so character normalization remains inspectable in terminals without relying on glyph appearance. The package-inspection example reports current availability and does not download anything.

## Bounded applications and pending depth

Stemming/lemmatization, grammatical annotation, learned static/contextual embeddings, HMM/CRF training, topic models, pretrained Transformer fine-tuning, full translation/summarization/dialogue pipelines, BLEU/chrF/ROUGE/BERTScore implementations and speech-recognition/synthesis applications require their own datasets, versions and evaluation records. They are explained as distinct methods and later work. The chapter's local alternatives demonstrate classical tokenization and representation, three fitted text baselines, attention masking, a bounded span extractor, exact-span evaluation, document/language diagnostics and synthetic audio representation.

Independent human language/translation judgments, learner transfer testing, full pretrained model application runs, browser rendering and PDF publication review remain pending. A keyword or pattern baseline's successful local output is not evidence of general language understanding. A metric score does not establish factual consistency, fairness or conversational utility.
