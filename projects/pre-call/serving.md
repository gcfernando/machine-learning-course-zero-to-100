# Serve the frozen pre-call model locally

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Run and reproduce</strong></p>

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

[Course home](../../README.md) · [Classical decision project](model.md) · [Batch and monitoring exercises](../operations/README.md)

After running the declared model activity, run the real HTTP check from the course folder.

```powershell
python projects/pre-call/check_service.py
```

The check opens a loopback HTTP server, sends requests through urllib, records evidence and closes the server. It verifies 18 combinations of count and channel, malformed requests, an unknown route, trusted artifact rejection, compatible reload and 40 concurrent requests with four client workers.

To keep the endpoint running for your own client, open a terminal in the course folder.

```powershell
$taskDigest = (Get-Content projects/pre-call/evidence/approved-digest.txt).Trim()
python projects/pre-call/service.py --digest $taskDigest --port 8765
```

Leave that terminal running. In another PowerShell terminal enter this request.

```powershell
$taskBody = '{"schema":"pre-call-v1","prior_contacts":3,"channel":"phone"}'
Invoke-RestMethod -Uri http://127.0.0.1:8765/predict -Method Post -ContentType application/json -Body $taskBody
Invoke-RestMethod -Uri http://127.0.0.1:8765/health
```

The response contains probability_subscribed, contact, version and unknown_channel. The probability means estimated subscription within seven days under the synthetic generator. contact follows the policy frozen on the third cohort. The model version is pre-call-model-1. The endpoint binds to 127.0.0.1. Press Ctrl+C in the server terminal when finished.

A request must have exactly the three named fields. prior_contacts may be a whole number from zero to one million, or null for a missing count. The model fills null with its training median of three. channel must be nonempty text of at most 80 characters. An unknown channel uses the original fitted encoder's zero indicators and is flagged. Requests with unknown schema, negative count, true/false count, fractional count, missing fields or invalid JSON receive HTTP 400 with a readable error. A request to an unknown route receives 404. Request bodies are limited to 4,096 bytes and the body-read timeout is three seconds.

The artifact contains only numeric coefficients, category strings and schema metadata in JSON. Its digest is supplied separately at startup. trusted_load verifies the bytes before reading parameters, checks schema and numeric structure, then validates a prediction. The approval digest and artifact are local course release inputs. Their verification assumes the supplied digest is trusted. The endpoint applies fixed preprocessing, classifier coefficients, logistic calibration and policy. It performs no fitting.

The model activity exports these parameters before opening final outcomes. Eighteen parity cases compare the numerical runtime with scikit-learn at tolerance 0.000000000001. The saved export-parity.json records the expected probabilities. The HTTP check verifies identical results over the actual local socket.

During the recovery exercise an incompatible candidate fails the digest check before activation. A separate compatible-digest/incompatible-schema test also fails. The serving artifact retains its approved version. Reloading the approved bytes restores exactly the original prediction. The check then sends 40 requests from four threads. service-report.json stores median, 95th percentile and maximum elapsed milliseconds, with a five-second request timeout selected in the test. This is a local smoke requirement. Machine load, network conditions and traffic patterns would need their own service targets.

The earlier local batch fixture records six unique predictions and two rejects, then reconciles four labels at its first reporting date and five at the next. Its deliberate length rule has a distinct schema. Use the linked operations activity for retry and monitoring logic, and this endpoint for the actual pre-call coefficients. Complete integrated pre-call prediction logging and delayed label reconciliation remain pending in the full capstone.

## Practical task

Send a request with prior_contacts set to -1. Read the error, correct the count to null, and retry. Compare the probability to a request with the count set to 3. Explain why those two valid requests agree. Then change channel to a new name and identify the response field that marks the difference.

<details><summary>Worked answer</summary>

The negative count returns HTTP 400. null and 3 produce the same probability for the same channel because three is the stored training median. A new channel sets unknown_channel to true and leaves the fitted feature width unchanged. This encoding supplies a computational result, while the unfamiliar input still requires a source review.
</details>

For a fresh retry, omit channel, then restore it as email. The incomplete request returns 400. The repaired request returns 200 with unknown_channel false. The endpoint checks exercise both forms. Learner navigation and independent transfer review remain pending.

Sources read on 2026-12-03 include Python Software Foundation, Python 3.12 http.server documentation, supporting request handlers, threading and response headers, and urllib.request documentation, supporting the HTTP test client. All code and artifacts are original course materials. [HTTP server reference](https://docs.python.org/3.12/library/http.server.html), [Client reference](https://docs.python.org/3.12/library/urllib.request.html)


## Try one request and inspect later outcomes

From the course folder run the commands below. The CLI and HTTP path share schema validation, artifact loading and prediction. The monitoring command makes 99 HTTP requests representing 96 distinct final-cohort calls and prints three as-of snapshots.

```powershell
python projects/pre-call/score.py --request projects/pre-call/data/sample-request.json
python projects/pre-call/monitor.py
```

[Worked interpretation and transfer exercise](../../39-mastery-assessments-and-capstones/scorecard.md)

[🧪 Recover and replay the fitted HTTP prediction ledger](ledger.md)


## Connection to the shared call project

The FastAPI teaching form calls the same frozen scorer as the loopback HTTP example. Use a valid request, an unseen channel and a negative-count probe to compare their responses.

From the course folder, run `python projects/pre-call/course_cases.py schema`. [Experiment code](course_cases.py) · [Setup, data and client walkthrough](lesson.md)
