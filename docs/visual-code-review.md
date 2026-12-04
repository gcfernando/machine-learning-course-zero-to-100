# Visual and code pair review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

All **538 manifest pairs** now have a recorded visual judgment and passed the reusable audit: `python tools/check_visual_code_pairs.py` from the course root. It requires Python-Markdown (`markdown`), Pillow and NumPy, plus the course's local marker parser. Arial on Windows or DejaVu Sans on Linux supplies contact-sheet labels. The complete review was performed on the Windows host. Rebuilding the six beginner figures and the corrected sum-proof figure requires Matplotlib.

The audit decodes every real PNG and checks its format, dimensions, luminance range, contrast and non-background content. Every image exceeds the 480 by 160 minimum; the minimum observed width and height are 680 and 190 pixels. These are readability proxies, not OCR or a guarantee of legibility. All 538 image paths, decoded pixel images and example IDs are distinct. Each image actually renders as an HTML image inside its owning marked page/ID, with a nonempty alternative. There are 439 fixture-family IDs: shared families intentionally reuse datasets/settings across different cases and are listed in the report.

All 538 current inline-code fingerprints match both the manifest and the recorded observed execution. Ordinary observed outputs equal their expected outputs; the one intentional TypeError case records the matching recovery. This check verifies current source identity against observed evidence; it does not rerun every dependency-heavy program. All 30 available Chapter 08 figure-generation label records contain a checked result equal to an observed output line. Six new Chapter 32 figures have explicit reproducible label specifications and code fingerprints. Complete literal output also occurs in 186 image alternatives; literal overlap alone does not establish semantic correctness.

Concrete defects corrected in this pass:

- Six Chapter 32 units previously shared two generic raster assets. They now have six distinct, example-specific figures and matching alternatives. Their [label specifications](../evidence/visual-code/pilot-figure-specs.json) and [renderer](../tools/rebuild_pilot_pair_figures.py) are retained.
- Chapter 21.2 contained unescaped opening brackets for half-open intervals in its alternative. The Markdown renderer produced a broken image/link. Escaping those brackets restores the actual image while preserving the interval meaning.
- Thirty Chapter 08 pages directed readers to compare a selected checked result with the program's final output line, although many programs print additional diagnostics or inverse transforms. The instruction now refers to the matching result in the program output. The code and exercise prompts are unchanged.

## Full visual review after checkpoint 04

A fresh agent inspected every one of the **538 figures** on **90 contact sheets**, with the recorded paired-program output printed alongside. This adds the **509 pairs** outside the earlier 29-figure sample. The review covers 223 topics, 305 sections, nine subsections and one subtopic. It checked visible labels, quantities, units, signs, denominators, scales, markers, clipping and the numerical or conceptual relationship depicted by each case. The agent reopened native rasters for the derivative sign, category-frequency bars, notation expansion, importer counts and the corrected sum-proof diagram.

Each judgment records its stable ID, page, figure path, image/code fingerprints, case transcription, observed output and the scope of the relationship checked. The [full per-ID record](../evidence/visual-code/full-reviewed.json) binds these judgments to the distributed files. The reusable auditor requires all 538 judgments and rejects an image, code or observed-output mismatch. The [sheet renderer](../tools/build_visual_review_sheets.py) reproduces the retained sheets from that record. Its output includes the first sheet at [batch 00](../evidence/visual-code/full/batch-00.png), the corrected proof at [batch 79](../evidence/visual-code/full/batch-79.png), and the final sheet at [batch 89](../evidence/visual-code/full/batch-89.png).

The review found one additional alignment defect in **33.5.1**. The earlier picture showed the direct proof that a sum of two even integers is even, while the paired program checks triangular sums. The lesson teaches both proofs. The replacement now shows the base case, induction assumption, addition of n+1 and the exact code-checked values 1, 3, 15 and 55 for n=1,2,5,10. Its alternative describes the same steps. The [rebuild script](../tools/rebuild_reasoning_pair.py) retains the figure labels and layout. The agent opened the replacement at its supplied size and checked the algebra and sums. The lead independently reopened the replacement and checked all four code cases and its induction step. Both judgments are recorded with the figure fingerprint.

The earlier [29-figure review](../evidence/visual-code/sample-reviewed.json) remains available with its own fingerprints. It checked all four teaching roles. The [all-pair measurements](../evidence/visual-code/pairs.json) report both the earlier sample count and full-review count.

## Acceptance and scope

All 538 diagrams are accepted for their declared worked cases after the correction above. Some diagrams show an input, intermediate operation or conceptual boundary. The adjacent program can print additional diagnostics. For these figures the record identifies the case relationship and retains the complete observed output. The review found no remaining contradiction between a pictured value or relationship and its paired worked case.

This is an AI agent review with inherited course context. It establishes recorded visual inspection and case-level agreement. Human comprehension, screen-reader use, renderer/theme contrast and learning transfer require their own observations. Figure correctness also supplies only part of the evidence for the broader technical correctness of a lesson.
