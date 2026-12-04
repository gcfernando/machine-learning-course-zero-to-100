# Advanced applications and content review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

This review covers the Chapter 15-40 inventory, selected mathematical and executable checks, three new applications, and the fitted pre-call recovery exercise. It supports a course with runnable worked material and explicitly bounded specialization coverage. It does not certify every advanced topic as a complete practical treatment or record independent beginner learning outcomes.

## New applications that ran

| Chapter and entry point | Observed result | Evidence and practical lesson |
|---|---|---|
| 29: `distributed_cpu.py` | Two actual spawned CPU workers train 80 synthetic observations for 50 synchronous steps. Every update matches serial calculation within 1e-12; final weights are approximately [2.999941, 1.999978]. An abrupt worker exit is detected, new workers resume a committed checkpoint, and a 40/39 shard check preserves count weighting. | [Lab and answers](../29-distributed-and-scalable-machine-learning/distributed-training-lab.md), [report with PIDs, hashes and timing scopes](../29-distributed-and-scalable-machine-learning/distributed-evidence/report.json) |
| 21: `edge_onnx.py` | A fitted scaler/classifier exports to an 803-byte ONNX graph and reloads through CPUExecutionProvider. Eight final synthetic images give identical labels and maximum probability error 6.30e-8, below 1e-5. Four malformed input cases, checksum corruption and schema mismatch are rejected; approved recovery passes. | [Lab and answers](../21-computer-vision-cv/edge-export-lab.md), [runtime and benchmark report](../21-computer-vision-cv/edge-evidence/report.json), [actual artifact](../21-computer-vision-cv/edge-evidence/bars.onnx) |
| 37: `offline_asr.py` | PocketSphinx actually decodes a permitted waveform with its default installed acoustic/language models. Original and half-gain conditions have WER 0; fixed noise yields .25 and resampling yields .50. Independent edit fixtures verify substitution, deletion and insertion scoring. | [Lab and answers](../37-audio-and-speech-ml/offline-recognition-lab.md), [hypotheses and edit alignments](../37-audio-and-speech-ml/asr-evidence/report.json), [pinned source/transcript evidence](../37-audio-and-speech-ml/asr-evidence/source.json), [retained upstream license](../37-audio-and-speech-ml/asr-evidence/POCKETSPHINX-LICENSE.txt) |

Run from the course root using Python 3.12. The distributed lab requires NumPy. The two other applications use a separate environment installed from [direct dependency pins](advanced-application-requirements.txt). The complete [observed Windows environment](advanced-application-windows-lock.txt) is retained separately; A separate fresh Ubuntu virtual environment installed the same direct dependencies and passed all three labs. [Linux execution receipt](../evidence/setup-linux-advanced.json) The direct dependency list leaves platform-specific transitive resolution to the installer. Source fingerprints in all three reports matched the scripts during final checking. The new companions' local file links resolve.

The ONNX benchmark records 20 warmups and 200 calls per configuration, reporting median and NumPy linear-interpolated p95. Observed medians were approximately .444 ms for the original pipeline, .0285 ms for one ONNX image and .0402 ms for an eight-image batch. The wrapper validates inputs; image preprocessing, transport and queueing are excluded. The distributed serial loop and spawn/train/shutdown timings have different scopes, and no parallel speedup is claimed. Timing values describe this run and will vary with machine load.

![Two actual synthetic test images, word error rates for four dependent speech conditions, and measured CPU inference medians.](../assets/figures/evidence/advanced-release-audit/applications.png)

The figure was visually inspected for legibility and agreement with the saved reports. The speech conditions all transform one 2.78625-second recording, so they are dependent and do not estimate population ASR accuracy. The waveform has 44,580 signed 16-bit mono samples at 16 kHz. A [WAV container](../37-audio-and-speech-ml/asr-evidence/goforward.wav) retains the pinned raw PCM bytes; [derived-file hashes](../37-audio-and-speech-ml/asr-evidence/derived-wav.json) document that operation. No microphone, private recording, online transcription or reference-constrained grammar is used.

## Independent inspection and executable checks

The [machine-readable review](../evidence/advanced-release-audit/review.json) inventories all 26 chapters from 15 through 40 and records eight additional executable samples. Zero missing local file targets were found in that inventory; this is a file-existence result, not a proof of every fragment anchor or rendered layout.

The additional samples check exact Shapley values and integrated-gradient completeness at changed inputs in Chapter 16; entity boundary/type discrimination and first-token causal attention in Chapter 20; the actual rolling-origin forecasting lab in Chapter 19; the actual finite-horizon cart environment in Chapter 24; and lexical/dense/hybrid retrieval in Chapter 36. They all passed. Source inspection also considered training-only vocabulary/transforms, baseline dependence of explanations, RL termination/truncation, and ranking denominators. These are expert spot checks, not observed beginner transfer tests.

The earlier [specialization cross-review](specialization-cross-review.md) records 172 passed worked/exercise/retry/lab executions for Chapters 30, 34, 35, 38 and 39 and three corrected defects. Chapter 35 subsequently gained a separate [held-out, censoring-aware comparison](../35-survival-and-time-to-event-analysis/heldout-comparison.md) using 120 training and 80 distinct evaluation machines. Its IPCW Brier values agree between independent recordwise and vectorized calculations, censoring support is checked, and calibration/discrimination assumptions are explicit. The Chapter 35 evaluation numbers and their fixed-fit uncertainty are recorded in its own report, rather than inferred from the chapter's tiny teaching examples.

The existing [three-case verifier](../tools/check_worked_cases.py) was inspected and run. It verifies script fingerprints, original fixture inputs, changed exercise/retry outputs and their occurrence in the answer keys. It passed **474 cases across 158 nodes**, recorded in [the replay report](../evidence/advanced-release-audit/worked-cases-run.json). A non-vacuity assertion was added so an empty discovered fixture set cannot report success. Its answer-key check confirms that the printed output occurs in the key; it does not judge the explanatory prose, prove conceptual transfer, or cover nodes outside this fixture format.

## Fitted prediction ledger cross-review

The [ledger exercise](../projects/pre-call/ledger.md) ran through the actual fitted-model loopback HTTP service and SQLite. An abrupt child-process exit left an uncommitted row; reopening recovered exactly three earlier committed rows and excluded the unfinished row. Completing 99 requests produced 96 unique predictions and three exact replays. Independent checks changed the payload, result and digest separately under an existing call ID; every conflict was rejected and the original stored row remained unchanged.

At the three as-of dates, visible/labelled counts were 5/0, 96/35 and 96/96. Brier was undefined at zero labels, then .2228219470 and .2151588187. The check confirms use of only labels available at the reporting cutoff. [Executable independent checks](../evidence/advanced-release-audit/check_ledger.py) and [observed result with the ledger source fingerprint](../evidence/advanced-release-audit/ledger-run.json) are retained.

Inspection found that unknown ledger CLI arguments silently ran the demo. Argparse now provides help and rejects unknown arguments or a missing internal crash-path operand with exit status 2. The independent check covers those cases after the fix. The exercise owns and removes a temporary database. It demonstrates process-interruption transaction recovery; it does not measure power-loss durability, filesystem faults, replicated storage, sustained concurrent writers or persistent production operation.

## Remaining depth and evidence limits

| Area | Remaining work beyond the bounded working lessons |
|---|---|
| 15-17: evaluation, explanations and responsible ML | Broader external datasets, explanation stability/user studies, domain-specific fairness acceptance, actual privacy mechanism accounting and deployment threat validation. Defensive/security examples remain conceptual and local. |
| 18-24: deep learning, sequences, language, vision, recommenders, foundation models and RL | Full-scale model training and tuning, representative external benchmarks, accelerator evidence, richer recommendation experiments and generalization beyond the supplied small tasks. Existing PyTorch training source was inspected in this review but its dependency-heavy training was not independently run here. |
| 25-29: systems and operations | The fitted HTTP/monitor/SQLite chain and actual local two-process training now exist. Production load/SLO validation, multi-host collectives, FSDP/ZeRO, accelerator serving and real target-device power/thermal/memory tests remain open. |
| 30-36: datasets, projects, math, uncertainty, survival and retrieval | Small worked applications and the held-out survival comparison run. Broader external validation, more difficult capstones, survival assumption diagnostics under dependent censoring and larger approximate-nearest-neighbor systems remain open. |
| 37: audio | One permitted utterance now runs through an actual recognizer. Multi-speaker held-out ASR, representative noise conditions, speaker recognition, TTS and audio-generation projects remain open. |
| 38-40: research, mastery and beginner cleaning | Reproducible calculations and learner tasks exist. Independent beginner transfer, full capstone assessment and operational acceptance have not been established by this expert review. |

Review independence is bounded. I originally authored the small lessons in Chapters 17, 21, 25, 28, 29, parts of 33 and 37, so checking those here is an author retest. The Chapter 16/20 samples and earlier 30/34/35/38/39 cross-review inspect another author's material. The new applications were authored in this pass and sent to separate agents for independent review; their separate evidence should be considered alongside this note. Structural/browser accessibility checks are owned separately. No global index, curriculum manifest or packer was edited in this pass.


## Separate application review received

A separate agent independently ran the two-worker Chapter 29 lab and observed distinct original/restarted process IDs, exact serial parity, checkpoint corruption rejection and the 40/39 aggregation check. In a personal script copy, declaring checkpoint step 19 after 20 completed updates was accepted as approved bytes but failed final parity, demonstrating why checksum identity does not establish semantic consistency. The [independent result](../evidence/accessibility/distributed-lab-cross-review.json) records the run. The companion now gives concrete temporary-checkpoint copy instructions and identifies its timing values as a historical run.
