# First-run build evidence

<!-- page-design: review -->

> [!IMPORTANT]
> **🟪 Review record · Read this evidence with its stated scope and date. The current course controls are described in the reading guide.**
>
> **[📚 Chapter 00–40 route](../docs/course-route.md)** · [🧭 How to navigate](../docs/reading-guide.md)

<!-- /page-design -->


Nine starter scripts executed successfully on Windows using Python 3.12.10. Five-order predictions are No, No, Yes, Yes, Yes, with four correct out of five. Candidate training scores are 2, 3 and 2, selecting threshold 4. Evaluation predictions give two agreements out of three. Actual outputs and source hashes are in first-run-output.json. Practical quiz and retry threshold calculations passed explicit assertions. Topic pages now have examples matching their individual objectives, with a changed input for each quiz.

The first-run PDF contains 21 pages at this revision. It includes the arithmetic bridge, practical quizzes in reading order, an answer key and retries. Hints and folded inline answers appear after the teaching pages in the print edition. Selectable text, English language metadata, document title, topic bookmarks, internal lesson links and embedded images were checked with PyMuPDF. Local companion links use paths relative to exports. The full page contact sheet and a larger sample were visually inspected for reading order, unclipped plots and readable code. Long code blocks continue across page boundaries. Tagged structure, assistive-technology testing and complete external viewer link testing remain pending.

The resumed first-run agent performed Tutor, Python, graph design and page composition work. The root agent owns integrated review and pilot scoring. These are author reviews with stated prerequisites, and there was no external beginner participant. macOS/Linux command execution and whole-course acceptance remain pending. Research sources actually read are recorded in docs/first-run-sources.md.

Rebuild the export from the course folder with python tools/export-first-run.py using the build environment with PyMuPDF, Markdown and Pillow. Learner scripts use the Python standard library.
