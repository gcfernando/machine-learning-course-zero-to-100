# Repository standards

> [!NOTE]
> 📚 The [documentation index](documentation.md) links the learner, contributor and maintainer guides.

## Layout

Numbered directories contain chapters, exercises and solutions. Keep shared teaching assets in `assets/`, reusable checks in `tools/`, project labs in `projects/` and source or review records in `docs/` and `evidence/`. Preserve lesson IDs, anchors and case-sensitive paths when updating the course.

Keep repository policies at the root and issue forms, pull request guidance and workflows in `.github/`. Use UTF-8, LF line endings and a final newline for repository administration. The course manifest records the byte fingerprints of distributed material.

## Automation

Pin external GitHub Actions to full commit SHAs and set a timeout for each job. Workflows default to read-only repository access. Only the release publication job needs write access. Dependabot checks the action pins weekly.

Run `python .github/scripts/check_repository.py` with Python 3.12 to check the metadata. The [contribution guide](CONTRIBUTING.md) describes the course checks and the version-tag workflow.

## Course ZIP

From a Git checkout, run `python .github/scripts/package_course.py ../course.zip --tag v1.0.0` to build the 1.0.0 archive locally. The script packages tracked files and checks the tag against the first version in the changelog. Omit `--tag` for a development build.

Git normalizes line endings in the teaching materials. The packager restores the line endings recorded by the course fingerprints, using `.github/scripts/archive-newlines.json` for historical files with mixed endings. A content change fails packaging until its manifest fingerprint matches the reviewed file. Extract the ZIP before running the [course verification procedure](docs/verify.md).
