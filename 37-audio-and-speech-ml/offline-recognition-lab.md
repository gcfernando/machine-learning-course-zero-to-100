# Recognize a permitted speech fixture offline

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Install the [pinned advanced environment](../docs/advanced-application-requirements.txt), then run `python 37-audio-and-speech-ml/offline_asr.py` from the course root. The decoder uses PocketSphinx 5.0.4 and its installed US-English models. After package installation, the fixture and decoding run use local files. [Source](offline_asr.py) | [Observed alignments](asr-evidence/report.json)

## Inspect the source and format

The 89,160-byte speech fixture is from the CMU PocketSphinx public test repository, at the commit pinned in [source.json](asr-evidence/source.json). Its accompanying [repository license notice](asr-evidence/POCKETSPHINX-LICENSE.txt) is retained. The source record identifies the exact audio path, checksum and upstream transcript evidence. The installed model assets are supplied by the package and their file hashes are recorded; they are not bundled again with this course.

The recording contains 44,580 signed 16-bit little-endian mono samples at 16,000 Hz, or 2.78625 seconds. Its reference contains four words. The reference is used only for scoring; it is not supplied as a constrained grammar or decoder target. The recognizer independently returns a hypothesis from the waveform.

[Listen to the permitted fixture in a WAV container](asr-evidence/goforward.wav). Its PCM samples are byte-identical to the pinned raw source; [conversion evidence](asr-evidence/derived-wav.json) records both fingerprints.

## Compare controlled input conditions

| Condition | Observed hypothesis | Word error rate |
|---|---|---:|
| Original | go forward ten meters | 0 |
| Half gain | go forward ten meters | 0 |
| Added noise, std 300 PCM units | go forward ten years | .25 |
| Filtered downsample to 8 kHz, then return to 16 kHz | go forward and majors | .50 |

Each condition transforms the same recording and therefore supplies dependent evidence. This is a small decoder/application check, with one speaker and one utterance. It supplies no population ASR accuracy estimate. Noise and bandwidth changes cause errors on this fixture. A real benchmark needs disjoint speakers/recordings, representative conditions, permission and more labels.

The score lowercases, keeps ASCII letters/digits, separates punctuation and splits whitespace. Dynamic programming finds a minimum-edit word alignment. Ties prefer diagonal match/substitution, then deletion, then insertion. Substitutions, deletions and insertions are divided by four reference words. The noisy result has one substitution; the resampled result has two. Insertions can make WER exceed one. An empty reference is rejected under this declared scoring contract. Invalid empty or odd-length PCM buffers are also rejected.

## Practical task

Before opening the answer, align reference `go forward ten meters` with hypothesis `go forward meters`. Identify the edit count, denominator and WER. Run the existing independent edit checks, then inspect the noisy decoder alignment to distinguish scoring correctness from recognition quality.

<details><summary><strong>Worked answer</strong></summary>

Deleting `ten` is one edit over four reference words, giving .25. The code also checks one substitution and one insertion fixture at .25 each. A correctly implemented metric can score a poor recognizer; these are distinct checks.

</details>

**Retry.** Use hypothesis `go forward ten big meters`. Explain why the denominator stays four, and what input-condition evidence would be needed before claiming an ASR improvement.

<details><summary><strong>Retry answer</strong></summary>

`Big` is one insertion, so WER=.25. The denominator counts reference words. Compare a frozen recognizer on matched independent test recordings under a prespecified condition and report uncertainty; changing one known fixture does not establish a general improvement.

</details>

[PocketSphinx decoder API](https://pocketsphinx.readthedocs.io/en/latest/pocketsphinx.html) | [Pinned upstream source](asr-evidence/source.json) | [Chapter](README.md)
