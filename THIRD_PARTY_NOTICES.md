# Third-party notices and provenance

> [!NOTE]
> 📚 The course's MIT license and the notices for material used in individual labs are available alongside the source. [Repository license](LICENSE) · [Course source log](docs/sources.md)

## PocketSphinx speech recording

Chapter 37 includes `goforward.raw` from the CMU PocketSphinx test collection and a WAV copy containing the same PCM samples. The source record identifies the upstream commit, path and SHA-256 digest. Keep the upstream notice with redistributed copies. The acoustic model and pronunciation dictionary are supplied by the separately installed PocketSphinx package. [Upstream notice](37-audio-and-speech-ml/asr-evidence/POCKETSPHINX-LICENSE.txt) · [Recording provenance](37-audio-and-speech-ml/asr-evidence/source.json) · [WAV conversion record](37-audio-and-speech-ml/asr-evidence/derived-wav.json)

## Datasets

The Iris exercise loads the copy of the Iris dataset distributed with scikit-learn. The optional Bank Marketing exercise reads a separately obtained UCI archive. Its course report records the inspected file's fingerprint and aggregate counts. Other practice chapters use synthetic fixtures, including the order-cleaning records and the pre-call capstone. Consult each source card for the dataset provider and applicable reuse terms. [Dataset source cards](30-practice-datasets/source-cards.md) · [Cleaning fixture inventory](docs/cleaning-datasets.md) · [Capstone data contract](projects/pre-call/README.md)

## Software and references

The Python packages used for numerical computing, plotting, model training, export, speech recognition and experiment tracking carry their respective upstream licenses. The verification guide identifies the dependency files for each environment. Lesson source logs attribute external documentation and papers. [Verification environments](docs/verify.md) · [Subject and source inventory](docs/subject-inventory.md)
