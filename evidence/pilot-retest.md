# Independent beginner pilot retest

<!-- page-design: review -->

> [!IMPORTANT]
> **🟪 Review record · Read this evidence with its stated scope and date. The current course controls are described in the reading guide.**
>
> **[📚 Chapter 00–40 route](../docs/course-route.md)** · [🧭 How to navigate](../docs/reading-guide.md)

<!-- /page-design -->


Date: 2026-12-03. Reviewer: independent agent, starting at README.md. This is a task-based reviewer walkthrough, not evidence from a recruited human beginner. No worked-answer files, retry-answer sections, implementation source, or prior review evidence were opened. No lesson files were edited. All generated files are under evidence/pilot-retest-artifacts/.

Scoring: 0 = blocked; 1 = needed a hint or partial completion; 2 = completed independently from learner materials. Ordinary lesson instructions count as teaching material, not intervention; optional hints were not needed.

| Task | Score | Observed evidence |
|---|---:|---|
| Find and run the first order example | 2 | README gives exact command; first-prediction lesson explains table and loop. Running it produced all five rows and Correct: 4 of 5. |
| Read meter marks, units, and investigation | 2 | Opened the actual PNG and read its learner lesson; interpreted six crosses and the 22-unit gap correctly. |
| Reproduce an order row | 2 | Independently calculated and executed D: 4 >= 3, Yes prediction versus No observed, agreement False. |
| Recover from the wrong working folder | 2 | Induced missing-file error in C:/Gehan/Temp, moved into course root, checked the file exists, reran successfully. |
| Locate and attempt stock quiz using training only | 2 | Followed chapter 40 to topic 40.4; wrote training-attempt.txt with median 5 before opening stock-later.csv. |
| Explain accepted, duplicate, invalid, blank and unfamiliar warehouse rows | 2 | Independent tables matched supplied adapter outputs; all raw reports accounted for. |
| Demonstrate valid extreme and invalid quantities | 2 | 99 preserved/high, 0 accepted, -1 rejected, 2.5 and many invalid; distinct IDs with equal 99 both retained. |
| Prove saved rule survives later data | 2 | Before/after SHA256 and byte equality of contract, replacement 5; repeated after boundary file. |
| Fresh retry | 2 | Independently predicted median 7 from [2,7,11], then generated fixtures and verified accepted/review rows, 88 high, unknown warehouse, later blank 7, frozen bytes. |

Total: 18/18. This scoring evaluates independent completion in the available environment; it does not establish novice usability for all learners.

## Learner material read

- README.md
- 32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md
- 32-getting-started-from-zero/02-python-setup/README.md (recovery wording)
- 07-data-cleaning-and-preprocessing/04-handling-outliers/README.md and figures/7.4.png
- 40-clean-your-first-dataset/README.md and topic README.md files 40.1 through 40.4
- 40.2.1 text/count/duplicate rules and 40.2.2 median lesson
- data/cleaning/stock-train.csv, then only after saving the independent training decision, data/cleaning/stock-later.csv
- 40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/practice/40.4.md (prompt only)

## First orders and row reproduction

Commands executed from course root:

```powershell
python examples/first_run.py
python -c "items=4; prediction='Yes' if items >= 3 else 'No'; observed='No'; print('D', items, prediction, observed, prediction == observed)"
```

Output:

```text
A 1 No No
B 2 No No
C 3 Yes Yes
D 4 Yes No
E 5 Yes Yes
Correct: 4 of 5
D 4 Yes No False
```

By hand: D has four items; four is at least three, so the rule predicts Yes. The recorded outcome is No, so D is a false alarm. Four other rows agree, giving 4/5.

## Meter interpretation and next action

The actual plot has crosses at 10, 12, 14, 16, 18 and 40 on the horizontal meter-reading axis, measured in generic units. Each cross is one observation. The zero-based shared scale runs to 45. The vertical placement carries no separate quantity. No physical unit such as pressure or temperature is specified, so I would not invent one. The ordinary neighboring gaps are two units; 40 - 18 = 22 units. Investigate the original reading, meter/source log and process conditions before changing it. The quiz's 14 is below review limit 30; 42 exceeds it, but a source-confirmed pressure test supports retaining 42 with context/review rather than automatically replacing it.

Command and output:

```powershell
python examples/cleaning/7.4.py
```

```text
22
True
```

## Wrong-path recovery

Induced error:

```powershell
Set-Location -LiteralPath 'C:/Gehan/Temp'
python examples/first_run.py
```

Observed exit 1: Python cannot open C:/Gehan/Temp/examples/first_run.py, Errno 2, no such file or directory.

Recovery using lesson guidance:

```powershell
Set-Location -LiteralPath 'C:/Gehan/Temp/Machine-Learning-Zero-to-100'
Test-Path -LiteralPath 'examples/first_run.py'
python examples/first_run.py
```

Test-Path returned True; the complete program again printed Correct: 4 of 5. The issue was the working folder, not Python installation.

## Stock attempt, then program comparison

Before opening later rows, wrote training-attempt.txt: accepted recorded quantities 3,5,9; one exact S2 duplicate removed from median calculation; S4 blank uses median 5; S5 many quarantined. Four accepted + one duplicate + one invalid = six raw reports. The persisted training-only decision is in the artifact file. The actual adapter fit was run subsequently, after the later-row decision had also been written; its input was still the training file alone.

After opening the later file, independently wrote later-and-retry-attempt.txt: T1 west 99 is valid and high, warehouse unknown with original spelling in audit; T2 blank becomes saved 5. Two accepted, no quarantines. An unknown-warehouse audit row overlaps an accepted report and is not an extra raw report.

CLI help provided isolation flags without reading source:

```powershell
python stock.py --help
python stock.py fit --help
python stock.py apply --help
python stock.py fit data/cleaning/stock-train.csv --contract evidence/pilot-retest-artifacts/stock-contract.json --output evidence/pilot-retest-artifacts/stock-training
python stock.py apply data/cleaning/stock-later.csv --contract evidence/pilot-retest-artifacts/stock-contract.json --output evidence/pilot-retest-artifacts/stock-later
```

Observed fit: raw=6 accepted=4 audit=2 replacement=5. Apply: raw=2 accepted=2 audit=1 replacement=5. Generated CSVs matched the independent decision exactly:

| ID | Accepted result or review reason |
|---|---|
| S1 | north, 3, not filled, not high |
| S2 first | south, 5, not filled, not high |
| S2 repeat | duplicate review |
| S3 | north, 9, not filled, not high |
| S4 | south, 5, filled, not high |
| S5 | many, invalid_count review |
| T1 | unknown, 99, not filled, high; review preserves west as service_unknown |
| T2 | north, 5, filled, not high |

## Extreme, invalid and similar-record checks

Created boundaries.csv with header stock_id,warehouse,quantity and these reports:

```csv
X1,north,99
X2,north,99
X3,north,-1
X4,south,2.5
X5,south,many
X6,north,0
X7,north,
```

Prediction: X1 and X2 both retained/high because distinct IDs; X6 zero retained; X7 filled with 5. X3 negative invalid, X4 fraction invalid, X5 text invalid. Command:

```powershell
python stock.py apply evidence/pilot-retest-artifacts/boundaries.csv --contract evidence/pilot-retest-artifacts/stock-contract.json --output evidence/pilot-retest-artifacts/boundaries
```

Observed raw=7 accepted=4 audit=3 replacement=5. Clean/review CSVs confirm X1/X2 99 high; X6 0 not high; X7 5 filled; X3 negative_count, X4/X5 invalid_count.

## Frozen-rule evidence

Before applying the later file, copied contract bytes to stock-contract-before.bin using Path.read_bytes/write_bytes and printed SHA256. After apply and again after boundary apply, compared bytes and hashes:

```python
import hashlib
from pathlib import Path
p = Path('evidence/pilot-retest-artifacts/stock-contract.json')
# Before apply:
p.with_name('stock-contract-before.bin').write_bytes(p.read_bytes())
print(hashlib.sha256(p.read_bytes()).hexdigest())
# After apply:
print(p.read_bytes() == p.with_name('stock-contract-before.bin').read_bytes())
print(hashlib.sha256(p.read_bytes()).hexdigest())
```

Before/after SHA256: 5d6ad01dab60e1d1e9157a95d16e9e95ce448ddc8c643a19ad341a2e909d2c50. Byte equality True both after supplied later rows and after boundary rows. Stored replacement remained 5. PowerShell Get-FileHash was unavailable in this environment; the standard Python hashlib fallback produced the recorded evidence.

## Fresh retry

Opened only the retry prompt. Independently predicted median 7 from accepted recorded quantities [2,7,11], blank becomes 7, duplicate removed, invalid text reviewed. Six raw reports = four accepted + one exact duplicate + one invalid. Saved this reasoning before generating/running fixtures.

Created retry-train.csv with header stock_id,warehouse,quantity:

```csv
R1,north,2
R2,south,7
R2,south,7
R3,north,11
R4,south,
R5,north,many
```

Created retry-later.csv:

```csv
stock_id,warehouse,quantity
RL1,east,88
RL2,north,
```

Commands:

```powershell
python stock.py fit evidence/pilot-retest-artifacts/retry-train.csv --contract evidence/pilot-retest-artifacts/retry-contract.json --output evidence/pilot-retest-artifacts/retry-training
# Copied retry-contract.json bytes to retry-contract-before.bin before apply.
python stock.py apply evidence/pilot-retest-artifacts/retry-later.csv --contract evidence/pilot-retest-artifacts/retry-contract.json --output evidence/pilot-retest-artifacts/retry-later
```

Fit output raw=6 accepted=4 audit=2 replacement=7; apply raw=2 accepted=2 audit=1 replacement=7. Training clean quantities 2,7,11,7; R4 filled; duplicate R2 and invalid R5 in review. Later RL1 unknown warehouse, 88 preserved/high and east retained in review; RL2 north 7 filled. Byte equality True before/after apply. Retry SHA256: 2e8c1ef73cbdbe083ed4bc9f6afa5ea867d35c10458ad8dcccaeee5b36b4d9e7.

## Remaining learner-material observations

- The stock quiz asks to preserve separate similar records, but the supplied stock files do not contain a distinct-ID pair with identical remaining fields. The additional X1/X2 fixture exercised that behavior independently.
- Stock output uses reason service_unknown for an unfamiliar warehouse. The quiz explicitly identifies stock.py as a translation into the existing contract, so this did not block the attempt, but the vocabulary differs from the stock task.
- The displayed terminal text contains garbled navigation separators in several learner pages. Links remain identifiable and all requested tasks were completed.
- No production project, installation flow on a clean machine, worked answers, or general course completion was tested in this bounded pilot.
