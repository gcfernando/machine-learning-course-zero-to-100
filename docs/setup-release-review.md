# Windows and Linux setup release review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

This review covers native Windows and an actual Ubuntu Linux guest on the same Windows computer. macOS is outside the requested acceptance scope. A Linux guest executes Linux binaries and a Linux kernel; it does not establish bare-metal Linux, WSL or every distribution compatibility.

## Run the portable startup check

Start in the extracted `Machine-Learning-Zero-to-100` folder. Python 3.12 is the tested interpreter family. The standard-library examples need no third-party package. [The executable check](../tools/check_setup.py) runs both first examples with exact expected output, deliberately runs from the wrong folder and verifies recovery, and checks paths containing spaces and a non-ASCII character. It also checks UTF-8 CSV/JSON round trips, leading-zero identifiers and literal zero. Native imports run in subprocesses so a crashing library produces a recorded failure instead of terminating the entire check.

On Windows PowerShell, use explicit interpreter paths:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe tools/check_setup.py --output outputs/setup-stdlib.json
.\.venv\Scripts\python.exe -m pip install -r requirements-review.txt -r 01-prerequisites-programming-and-tooling/requirements.txt -r 06-exploratory-data-analysis-eda/requirements.txt
.\.venv\Scripts\python.exe tools/check_setup.py --profile review --output outputs/setup-review.json
.\.venv\Scripts\python.exe tools/check_setup.py --profile tooling --output outputs/setup-tooling.json
```

On Linux, use the distribution's supported Python 3.12 and virtual-environment support. Ubuntu 24.04 may need `sudo apt install python3-venv` before creating the environment:

```bash
python3 -m venv .venv
.venv/bin/python tools/check_setup.py --output outputs/setup-stdlib.json
.venv/bin/python -m pip install -r requirements-review.txt -r 01-prerequisites-programming-and-tooling/requirements.txt -r 06-exploratory-data-analysis-eda/requirements.txt
.venv/bin/python tools/check_setup.py --profile review --output outputs/setup-review.json
.venv/bin/python tools/check_setup.py --profile tooling --output outputs/setup-tooling.json
```

Explicit paths avoid shell activation and PowerShell execution-policy changes. Quote a whole path when it contains spaces; PowerShell requires `& "C:/path with spaces/.venv/Scripts/python.exe" ...`. A relative script path is interpreted from the current working folder. Return to the course root or use its quoted absolute path when recovering a missing-file error.

The `review` profile checks the scientific and documentation libraries; `tooling` checks the optional Chapter 1 library demonstrations. A successful import alone does not verify every algorithm or notebook. The separate project and lesson checks provide that evidence.

### Native CPU library recovery

If the Polars subprocess reports an illegal-instruction/native termination, inspect the CPU and virtualization support. The vendor documents a compatibility runtime. With the course's pinned Polars version, install:

```bash
python -m pip install "polars[rtcompat]==1.36.1"
python tools/check_setup.py --profile tooling
```

Replace `python` with the explicit virtual-environment interpreter above. This selects the supported conservative runtime. Do not disable CPU checks or install the older namespace-sharing `polars-lts-cpu` alongside Polars. The default runtime crashed in the audit guest and is retained as a failed case in the review record.

For Chapter 18, follow its separate CPU environment instructions. In a Python 3.12 virtual environment the tested framework command is `python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu`; then run `python tools/check_setup.py --profile neural` and the chapter's actual training/checkpoint checks. CPU tensor arithmetic in the setup check is only an installation smoke check.

## Observed platform results

Review date: 2026-12-03. Native Windows 11 build 26200, CPython 3.12.10, passed startup using the pre-existing interpreter and a newly created virtual environment with only pip. [Windows standard-library evidence](../evidence/setup-windows-stdlib.json) and [initial clean-environment evidence](../evidence/setup-windows-clean-venv.json) record the actual interpreter and outcomes.

WSL enumeration/status returned `Wsl/E_ACCESSDENIED`; Docker had no usable daemon. Git Bash is a Windows process and was not counted as Linux. An Ubuntu 24.04 cloud image was therefore booted with QEMU 11.1.3 and Windows Hypervisor Platform acceleration. The guest runs Linux 6.8.0-147-generic, Ubuntu 24.04.5 LTS and CPython 3.12.3. The source is extracted into `/opt/course with spaces`, and dependencies are installed inside `/opt/course-env`.

The Ubuntu image and QEMU archive were downloaded with normal TLS validation and checked against their publishers' SHA256 lists. The portable QEMU distribution needed an SDL3 runtime obtained from the official MSYS2 package mirror and verified by its published digest. No course learner needs QEMU; it is the review environment used because the installed WSL and Docker routes were unavailable.

The fresh Windows environment installed 66 compatible wheels obtained from official PyPI metadata and verified against published SHA256 values. The ordinary pip index operation stalled in this environment and was cancelled; the fallback used `pip install --no-index --no-deps` on the verified local wheel set. No TLS verification was disabled. [Wheel provenance](../evidence/setup-windows-wheel-provenance.json) records exact filenames, versions, URLs and hashes. The fresh environment then passed `pip check`, both [review](../evidence/setup-windows-clean-review.json) and [tooling](../evidence/setup-windows-clean-tooling.json) import profiles, and [seventeen command checks](../evidence/setup-windows-clean-projects.json). Those commands cover cleaning, EDA boundaries, supervised comparisons, both added labs, optimization search, production gate, pre-call fitting/approval/audit/HTTP service, operations and recommendation exercises.

The [actual Windows notebook check](../evidence/setup-windows-clean-notebook.json) executed the nine original code cells plus an ephemeral assertion that the kernel used the fresh environment's interpreter. The managed computer initially denied access to the default user `.ipython` directory; setting `IPYTHONDIR`, `JUPYTER_CONFIG_DIR` and `JUPYTER_RUNTIME_DIR` inside the writable virtual environment resolved that environmental restriction. The kernel spec was installed under that environment's prefix. PyZMQ emitted its Windows selector-thread fallback warning, and ipykernel reported its default local TCP transport. The notebook completed successfully.

The Ubuntu VM began from the downloaded cloud image and an initially fresh Python virtual environment. Subsequent repair/rerun boots reused that guest and environment; the final run is not claimed to be a second clean installation. [Linux project evidence](../evidence/setup-linux-projects.json) records the source archive hash, successful commands and final acceptance marker. Actual Linux [standard-library](../evidence/setup-linux-system.json), [scientific](../evidence/setup-linux-review.json), [tooling](../evidence/setup-linux-tooling.json) and [CPU neural](../evidence/setup-linux-neural.json) profiles passed. The project commands passed, including a real HTTP socket service, actual PyTorch 2.6.0+cpu training/checkpoint/reload, and a fresh Jupyter kernel executing all nine training-only notebook code cells. NNPACK reported unsupported virtual hardware; the CPU fallback computations and assertions passed.

The Linux refit exposed a meaningful reproducibility edge: approved-model serialization differed from Windows by tiny floating-point changes. The approved JSON and its separately recorded digest now remain read-only. A separately regenerated candidate must pass the release trust anchor, exact schema/category/policy checks, numeric parameter absolute tolerance 1e-12, and probability tolerance 1e-12 with exact decisions on thirty fixed requests. [Linux differences](../evidence/setup-linux-pre-call-refit-portability.json) were at most 2.963e-16 for parameters and 8.327e-17 for probabilities; the candidate's bytes differ while the approved artifact is preserved. [Seven negative cases](../evidence/setup-linux-pre-call-refit-negative-checks.json) reject material, schema, policy and unknown-approval changes. The corresponding [Windows report](../projects/pre-call/evidence/refit-portability.json) remains byte-identical. See the [refit explanation](../projects/pre-call/model.md) for boundaries and commands.

Ubuntu Chromium 159.0.8154.6 completed all 164 interactive layout cases after installing the missing system library libatomic1. [Browser evidence](../evidence/accessibility/linux-browser-smoke.json)

The Linux guest also installed the advanced dependencies in a second fresh virtual environment. The ONNX export/reload lab, two-worker distributed training and recovery lab, and offline speech recognition lab all passed. [Linux advanced suite](../evidence/setup-linux-advanced.json)

The full replay also caught a Linux virtual-environment path bug. Resolving the interpreter symlink selected system Python. The verifier now preserves the selected interpreter path so the optional ONNX and speech suites keep their installed dependencies. The final Windows/Linux replay is recorded beside the ZIP.

## Priority review of Chapters 00 through 14

The complete curriculum-to-page mapping is maintained by the lead agent. This pass sampled the actual beginner route and high-risk examples; it is not an independent review of every claim in every page. The separate accessibility and learner reports identify their broader coverage and reviewer ownership.

- Chapters 00, 04, 08 and 12 were authored by the orientation reviewer, who recorded author retests in the broader learner sample. This setup pass separately exercised startup paths on Windows and Linux; it does not claim an independent full pedagogy review of those four chapters. Their source/checkpoint designs identify illustrative fixtures and prerequisite routes.
- Chapter 01 now links this setup checker. Dependencies remain optional until a library demonstration needs them; setup failures produce visible evidence.
- Chapters 02 and 03 retain worked prerequisites and qualified inference examples. Advanced derivations and dataset-specific claims remain subject to the limits recorded in their chapter reviews.
- Chapter 05's safe-join example explicitly rejects row multiplication. Clean-source Linux extraction exposed a real output-directory defect in `check_cleaning.py`; the checker now creates `outputs` before saving its result.
- Chapter 06 checks train/development/test chronology and label maturity, and has an actual fresh-kernel training-only notebook check.
- Chapter 07 retains its previously worked outlier review and corrected examples; its detailed audit evidence remains linked from that chapter.
- Chapter 09 distinguishes prediction on new groups from later observations of known groups. The audit preserves that distinction instead of silently substituting a random split.
- Chapter 10 used a hard-coded fresh-query label even when a learner changed the input. All twenty affected script/page pairs now print the actual query; the changed query 2.25 was run in each, with [verification evidence](../10-supervised-learning/label-fix-verification.json). The new [conditional-count lab](../10-supervised-learning/labs/README.md) compares a baseline, Poisson and fixed-alpha negative-binomial models on the same independent development days, includes residuals/dispersion and paired bootstrap uncertainty, and openly reports that the baseline wins this fixture.
- Chapter 11's fixed-candidate forest comparison is a small illustrative holdout example; it is not a nested selection experiment or a universal ranking of algorithms.
- Chapter 13's introductory clustering examples require the later real-data interpretation and stability cautions; a geometric fixture alone does not establish valid population segments.
- Chapter 14 now supplements declared diagnostic bars with [twelve actual fitted learning/validation curve records](../14-model-training-and-optimization/labs/README.md). Scalers are fitted inside each training-subset pipeline. The solution reports the observed negative development-minus-training gap rather than assuming development error must always be higher.

Both added plots were opened and visually checked: count units, residual direction, candidate styles, sample sizes, learning/validation axes and measured values are consistent with their numerical reports. Distinct markers and line styles supplement color. These checks do not represent a screen-reader review or a new real-world dataset evaluation.

## Primary setup references read

- [Python 3.12 virtual environments](https://docs.python.org/3.12/library/venv.html): environment isolation and explicit interpreter use.
- [Python on Windows](https://docs.python.org/3.12/using/windows.html): launcher and interpreter selection.
- [Python on Unix](https://docs.python.org/3.12/using/unix.html): distribution Python context.
- [Polars installation](https://docs.pola.rs/user-guide/installation/): supported `rtcompat` extra; [vendor runtime explanation](https://pola.rs/posts/polars-in-aggregate-dec25/) explains deterministic conservative-runtime selection.
- [QEMU downloads](https://www.qemu.org/download/): Windows distribution discovery; [Ubuntu cloud images](https://cloud-images.ubuntu.com/noble/current/): guest image and SHA256 list.
- [cloud-init NoCloud](https://cloudinit.readthedocs.io/en/latest/reference/datasources/nocloud.html): local read-only seed media and boot script.

All cited setup pages were read during this review. Per-lab primary API references are linked beside the new lab explanations. No external publication or paid infrastructure was used.
