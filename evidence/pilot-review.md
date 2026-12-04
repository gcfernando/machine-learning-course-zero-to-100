# Independent AI pilot walkthrough

<!-- page-design: review -->

> [!IMPORTANT]
> **🟪 Review record · Read this evidence with its stated scope and date. The current course controls are described in the reading guide.**
>
> **[📚 Chapter 00–40 route](../docs/course-route.md)** · [🧭 How to navigate](../docs/reading-guide.md)

<!-- /page-design -->


Date: 2026-12-03. AI walkthrough on Windows PowerShell, not a human beginner study. Started from README.md. Python already installed. No lesson edits. Editor/File Explorer installation and fresh ZIP extraction were not exercised.

## Before opening stock answers

Training stock replacement: 5. Raw training counts after keeping first S2, excluding its duplicate and invalid S5, are 3, 5, 9. Median is 5. This choice was written into attempted evidence commands before reading stock-later.csv, but both apply_patch and Set-Content to evidence/pilot-review.md were denied by filesystem access. The failed save is an environment limitation, not a completed persistence demonstration.

Accepted stock rows:

| Batch | ID | Warehouse | Quantity | quantity_filled | high |
|---|---|---|---:|---|---|
| train | S1 | north | 3 | False | False |
| train | S2 | south | 5 | False | False |
| train | S3 | north | 9 | False | False |
| train | S4 | south | 5 | True | False |
| later | T1 | unknown | 99 | False | True |
| later | T2 | north | 5 | True | False |

Review/audit: S2 second occurrence is duplicate (raw south, 5); S5 invalid_count (raw north, many); T1 accepted warning unknown warehouse (raw west, 99) and high flag. Preserve original spellings of every warehouse (north, south, west), including normalization audit for accepted rows. High rows stay accepted. T1 has separate identity and valid whole nonnegative quantity 99; new warehouse becomes unknown and stays in audit. Training has six raw reports = four accepted + one duplicate + one invalid. Later has two raw reports = two accepted, zero duplicate, zero quarantine. Later 99 is never part of fitting: stored 5 remains 5; T2 uses 5.

Fresh retry (practice/40.4.1.md) attempted before its answer: R1=2, R2=7, R3=11 are the recorded accepted training counts; median=7. Keep R1/2, R2/7, R3/11, R4/7 (filled=True); repeat R2 is duplicate; R5/bad is invalid. Four accepted + one duplicate + one invalid = six training reports. Later U1 stays 88, high=True, new warehouse unknown with original spelling retained in audit; U2 becomes 7, filled=True. Two accepted later. Stored replacement stays 7. The retry gives no actual warehouse spellings, so a literal raw warehouse audit cannot be completed without inventing input.

## Find, run, read and reproduce evidence

Root README links directly to the first prediction program and the cleaning chapter. `python --version` printed:

```text
Python 3.12.10
```

From the course folder, `python examples/first_run.py` printed:

```text
A 1 No No
B 2 No No
C 3 Yes Yes
D 4 Yes No
E 5 Yes Yes
Correct: 4 of 5
```

My row calculation: D has four items. Four is at least three, so the prediction is Yes; observed No makes a false alarm. A, B, C and E agree, giving four correct of five. These match the program.

The first cleaning example is found through README → Clean your first dataset → Read the raw order files. `python examples/cleaning/40.1.py` printed:

```text
7
```

I inspected the actual 40.1 chart. Its horizontal numbered marks are 0, 2, 4, 6, 8 reports, increasing by two. They are counts of reports, not a physical meter. Both bars begin at zero; Later reports ends at 3, midway between 2 and 4, and Training reports ends at 7, midway between 6 and 8. The end labels supply exact counts. Raw total is 7 + 3 = 10; repeated A002 still counts as a raw report.

For A003, the accepted recorded training counts are 2, 4, 40, 4. Sorting gives 2, 4, 4, 40; adding the middle pair gives 8 and dividing by two gives 4. Therefore A003 should become standard, items=4, filled=True, high=False. `python examples/cleaning/40.2.2.py` printed:

```text
[2, 4, 4, 40]
4.0
```

To inspect the row I used the same `read_rows`, `fit`, `apply` calls shown in 40.3.2 and selected A003. Exact command:

```powershell
python -c "from cleaning import read_rows, fit, apply; rows=read_rows('data/cleaning/train-orders.csv'); contract=fit(rows); clean,audit=apply(rows,contract); print(next(row for row in clean if row['order_id']=='A003')); print(len(clean), [r['reason'] for r in audit])"
```

Actual output:

```text
{'order_id': 'A003', 'service': 'standard', 'items': 4, 'filled': True, 'high': False}
5 ['duplicate', 'invalid_count']
```

Limitation: selecting the row using `next` and a generator expression uses prior Python knowledge; that exact syntax is not taught on the linked pages. The supplied matching script and its printed median are sufficient for checking the replacement without that extra command.

## Recovery evidence

1. `python examples/helloo.py` from the course root exited 1:

```text
C:\Program Files\Python312\python.exe: can't open file 'C:\\Gehan\\Temp\\Machine-Learning-Zero-to-100\\examples\\helloo.py': [Errno 2] No such file or directory
```

The setup lesson explicitly tells the learner to compare spelling. Correcting to `python examples/hello.py` printed:

```text
I can run Python
```

2. Running `python examples/cleaning/40.1.py` from the examples folder exited 1:

```text
C:\Program Files\Python312\python.exe: can't open file 'C:\\Gehan\\Temp\\Machine-Learning-Zero-to-100\\examples\\examples\\cleaning\\40.1.py': [Errno 2] No such file or directory
```

The repeated `examples` reveals the wrong current folder. The lesson says the working folder must contain cleaning.py. I returned to the course root and reran the identical command. It printed `7` and exited 0.

The environment also blocked writes when the shell tool's working directory was set to the repository. The parent reviewer supplied the workaround: keep tool working directory at C:/Gehan/Temp and use the relative Machine-Learning-Zero-to-100/evidence/pilot-review.md path. That successfully saved this report. This external workspace issue should not be attributed to the course.

## Answer comparison and limits

Only after writing the stock and retry decisions did I open solutions/40.4.1.md. The worked answer agrees with S1=3, S2=5, S3=9, S4=5 filled, T1=99 high/west unknown, T2=5 filled; it also agrees with retry median=7, R4=7, U1=88 high and U2=7. No changes were required after comparison.

The requested stock table is complete, but I did not build or execute a new stock cleaner. The chapter topic asks for a deliberate stock adapter or new cleaner, while the section asks for a submitted table. Those are different completion burdens. My manual separation proves the intended arithmetic and decision process; it does not demonstrate executable protection against refitting on later data. Treat executable transfer as unverified.

The stock retry describes a new warehouse without giving its spelling or warehouses for each training row. It supports the quantities and audit reasons above, but not a literal complete raw warehouse audit.

I read Markdown as raw text through the shell, so collapsed inline hints/answers on the arithmetic page were visible together. I did not use those answers for stock. Stock answer files were kept closed until stock and fresh retry attempts were recorded. No human novice or delayed retry was observed.

## Scores

Scores use 0=blocked, 1=hint/partial, 2=independently demonstrated. These describe this AI's observed walkthrough, not proof that a novice learned the material.

| Skill | Score | Evidence and limits |
|---|---:|---|
| Find and run | 2 | README command and linked first cleaning example located and run; exact expected output observed. Python was preinstalled. |
| Read and explain | 1 | Meter crosses, units, 22-unit gap and source check demonstrated after parent clarified the intended objective; see follow-up below. |
| Reproduce | 2 | Manual D decision and A003 median/flags agree with actual code output. Extra row-inspection syntax came from prior knowledge. |
| Recover | 2 | Misspelled filename and wrong working directory both failed, were diagnosed from lesson guidance and recovered successfully. |
| Transfer | 1 | Stock table and fresh retry independently agree with answer; no stock adapter/cleaner execution or executable frozen-contract test demonstrated. |

Total: 8/10 after meter follow-up. No answer or optional hint was needed for the stock table or retry, but executable transfer remains partial.

## Critical findings

- Root navigation provides a short route to runnable examples and a separate direct stock practice link. Windows commands executed with Python 3.12.10.
- Stock section allows a complete manual table transfer using the supplied median, duplicate, missing, unknown-category and high-value rules. The retry changes the numbers sufficiently to require calculating a new median.
- Topic 40.4 requires a new cleaner/adapter, while section 40.4.1 requires tables. A beginner completing the table could reasonably believe the task finished without ever demonstrating a working stock pipeline. Completion criteria should say which output is required.
- A learner can explain a frozen replacement manually; the stock task supplies no explicit runnable contract-persistence check for the new schema. This walkthrough therefore cannot certify end-to-end transfer.
- This was an AI with prior Python knowledge and an existing runtime. The evidence supports discoverability and command accuracy under those conditions. Human first-time installation, file saving and retention still need separate observation.

Additional direct lesson-command check: `python examples/cleaning/40.3.2.py` exited 1 with ModuleNotFoundError: No module named 'cleaning'. The file imports a root module while Python starts its import search in examples/cleaning. My earlier inline import from the root worked, but the exact documented script command does not. This is a material runnable-example defect.


## Required meter observation (follow-up)

The first README I opened did not include a meter row. The parent reviewer clarified that Read and explain specifically meant the 10–18 and 40 meter plot; rereading README then showed a new Step 7, Read the meter plot. Following that root link opened 07-data-cleaning-and-preprocessing/04-handling-outliers/README.md. I inspected its actual figure, figures/7.4.png, before opening any outlier answer.

Each cross is one meter observation. The printed labels are 10, 12, 14, 16, 18 and 40, all on the same horizontal axis labeled Meter reading (units). Axis ticks run 0–45 in steps of five. The five crosses from 10 to 18 are spaced two units apart. The cross at 40 is separated from 18 by 40 - 18 = 22 units. Vertical placement carries no second measurement here; all crosses share the same row.

The isolated 40 asks for a source check, not an automatic deletion. It is unusual compared with this group. Check the original meter/source record and operating context for a real process change or erroneous entry. The handling-strategies page says a technician confirmed 40 during a pressure test; I would keep 40 and its pressure-test context. Changing it to 30 would discard ten units of observed magnitude. For the topic quiz, 14 is below the declared review limit of 30, and 42 is above it; the log confirms 42 during a pressure test, so keep 42 with the confirmed context after review. These decisions were made without the answer file.

`python examples/cleaning/7.4.py` ran from the course root, exited 0 and printed exactly:

```text
22
True
```

This agrees with my gap calculation and the 40 > 30 comparison.

Score correction for the required E.1 wording: **Read and explain = 1**, because the parent had to identify the intended meter objective after my initial bar-chart interpretation. The meter reading itself is now demonstrated. The final score is **8/10**, superseding the earlier provisional 9/10 table total; other skill scores remain 2, 2, 2, 1 respectively. The course changed during the walkthrough, so navigation observations refer to the version actually read at each point.

