# Corrections and contributions

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](docs/course-route.md)**
>
> - [🏠 Course home](README.md)

<!-- /reader-cue -->

To reproduce a problem, record the lesson number, path, command, Python version, expected result and actual output. Use synthetic inputs. Include the step where a reader first encounters the problem. For fixture changes, update the data contract, worked example, figure, quiz key and retry together, rerun their checks and record a new fingerprint before packaging.

The learner examples work offline after Python is installed. Installing project dependencies and following external references can require internet access. Check the project README for its environment.

## Submit a correction

Open an issue for a reproducible lesson error, or submit a pull request against `main`. Include the lesson ID and describe what a learner will see after the change. Use the private reporting route for suspected vulnerabilities. For new data, figures or recordings, identify the upstream source and license. [Security reporting](SECURITY.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)

## Run the checks

Use Python 3.12 from the repository root. Run `python .github/scripts/check_repository.py` for repository metadata. For course structure and link checks, install `Markdown==3.9` and `jsonschema==4.23.0`, then run `python tools/check_structure.py`, `python tools/check_markdown_links.py` and `python tools/check_sequential_route.py`. Include the commands and results in the pull request.

For changes to exercises, rerun the affected chapter and project checks with their documented dependencies. The full replay runs in a disposable copy using separate core, advanced and tracking environments. [Environment setup and full verification](docs/verify.md)

## Distribute a version

CI checks the course on branch pushes and pull requests. A maintainer can push a tag such as `v1.0.0` after adding the matching version heading to the changelog. The workflow builds a ZIP, checks the extracted files and requires the recorded editorial release gate to pass before publishing a GitHub Release. Use the attached course ZIP for byte-for-byte verification of historical fixtures. [Changelog](CHANGELOG.md) · [Repository standards](REPOSITORY_STANDARDS.md)
