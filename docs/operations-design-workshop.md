# 🛠 Operations and research design workshop

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** Who can identify and recover the exact model and schema behind a deployed decision? Use [the data in lesson 26](../26-mlops-and-machine-learning-engineering/README.md#lesson-26-step-4) and [its worked reasoning](../26-mlops-and-machine-learning-engineering/README.md#lesson-26-step-5) to make a prediction. After the lab, [trace the application response](../26-mlops-and-machine-learning-engineering/README.md#lesson-26-step-7) and [try the lesson exercise](../26-mlops-and-machine-learning-engineering/README.md#lesson-26-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Use this workshop after the introductory systems chapters. Each case names its mechanism, applies it to a small stated fixture, and asks for a changed decision. These are local CPU calculations and simulations. The named orchestration, container and cloud products receive documented design orientation here; no vendor deployment is claimed.

Run all nine Python blocks with `python tools/check_operations_design.py`. Save a personal copy before changing a fixture. For each changed case, replace the original assertions with your predicted new result before running; the original assertions deliberately describe only the supplied fixture. [Course directory](chapters.md) | [Source and scope record](#sources-and-scope)

## Choose architecture and ownership

A build-versus-buy decision compares total lifecycle cost and constraints. A managed platform can operate the scheduler or endpoints, while your team still owns data validity, access policy, model evaluation and incident decisions. Cloud infrastructure adds compute, network, identity and storage dependencies. A cheaper option that violates a required data boundary is infeasible before cost ranking.

An edge inference design places a model beside the sensor, permitting operation through a network outage but imposing device memory, update and power constraints. An event-driven design reacts to an event identity rather than a timer. A multi-model system may route by a documented region or task; all routes need versioned schema and equivalent failure handling. Training architecture separates source snapshots, transformations, fitting, validation and artifact ownership. The [real two-worker training lab](../29-distributed-and-scalable-machine-learning/distributed-training-lab.md) exercises one synchronous distributed design.

```python
options = [dict(name="build", monthly=120, boundary=True),
           dict(name="managed", monthly=80, boundary=False)]
feasible = [x for x in options if x["boundary"]]
assert min(feasible, key=lambda x:x["monthly"])["name"] == "build"
models = {"north":"regional-v1", "south":"regional-v2"}
seen, results = set(), []
for event_id, region in [("E1","north"),("E1","north"),("E2","south")]:
    if event_id not in seen:
        seen.add(event_id)
        results.append((event_id, models[region]))
assert results == [("E1","regional-v1"),("E2","regional-v2")]
print("feasible",feasible[0]["name"],"unique routed events",len(results))
```

**Exercise.** Permit the managed option to satisfy the boundary. Which option wins? Change E2 to north; which model receives it? Explain why duplicate IDs with *different* payloads require conflict handling rather than unconditional deduplication.

<details><summary>Worked answer and retry</summary>

Managed costs 80 versus 120, so it wins under the stated constraints. E2 uses regional-v1. The same identity with changed content must be investigated or rejected; silently reusing either payload loses evidence. Retry with managed monthly cost 140: build wins. This fixture ranks a declared cost, not all real procurement risks.

</details>

## Register, promote and retire exact versions

A model registry assigns an immutable version to an artifact plus its schema, training data and evaluation record. A mutable alias such as champion points to an approved version. A tracked run and a registry are related but different: an experiment log need not implement model promotion permissions. The [DVC/MLflow lab](../26-mlops-and-machine-learning-engineering/local-tracking.md) actually restores dataset versions and downloads a tracked artifact. The small registry below exercises version identity and alias changes; it is not an MLflow registry service.

```python
registry = {"v1":{"schema":"items-v1","error":2.0},
            "v2":{"schema":"items-v1","error":1.5}}
champion = "v1"
candidate = "v2"
if registry[candidate]["schema"] == registry[champion]["schema"] and registry[candidate]["error"] < registry[champion]["error"]:
    champion = candidate
assert champion == "v2"
registry["v3"] = {"schema":"items-v2","error":1.0}
assert registry["v3"]["schema"] != registry[champion]["schema"]
print("champion",champion,"v3 requires contract review")
```

**Exercise.** Give v2 error 2.5. Does it replace v1? Why does v3's lower error not settle schema compatibility?

<details><summary>Worked answer and retry</summary>

It remains v1. A lower task error cannot prove callers satisfy a changed schema. Retry with equal error 2.0: the strict improvement rule keeps v1. A real release also needs latency, policy, permissions and fresh evaluation gates.

</details>

## Schedule dependencies and retrain deliberately

| Tool | Main unit to identify | Design question |
|---|---|---|
| Airflow | Dag with scheduled tasks and dependencies | Which tasks may run after an upstream failure? |
| Dagster | Persistent asset with declared production dependencies | Which stored asset is stale and how is it materialized? |
| Kubeflow Pipelines | ML component graph and portable pipeline definition | Which typed artifacts pass between component executions? |
| Prefect | Python flow with tracked execution state and task composition | Which retry/timeout applies to this flow run? |

These concepts overlap; this table is not a claim that one product alone supports a capability. Read the primary documentation below before selecting a tool. Continuous training adds a trigger, validated incoming data, reproducible fitting and a separate promotion decision. It does not mean every new label immediately replaces production. Technical debt appears when a duplicate hand-written schedule quietly bypasses shared validation; remove the duplicated dependency by centralizing the graph and its contract checks.

```python
deps = {"validate":set(), "fit":{"validate"}, "evaluate":{"fit"}, "propose":{"evaluate"}}
def schedule(failed):
    done, order = set(), []
    for _ in range(len(deps)):
        for task, needs in deps.items():
            if task not in done and task not in failed and needs <= done:
                done.add(task); order.append(task)
    return order
assert schedule(set()) == ["validate","fit","evaluate","propose"]
assert schedule({"validate"}) == []
new_labels, minimum_labels, drift_alert = 20, 10, True
train_candidate = new_labels >= minimum_labels and drift_alert
assert train_candidate
print("candidate trigger",train_candidate,"failed-validation schedule",schedule({"validate"}))
```

**Exercise.** Fail evaluate; which tasks run? Set new_labels to 9. Does the trigger authorize fitting? Name the unit you would inspect in each of the four tools before accepting a retry policy.

<details><summary>Worked answer and retry</summary>

Validate and fit run; propose does not. Nine labels fail the count gate. Inspect the Dag/task, asset materialization and its execution configuration, component/pipeline run, or flow/task run respectively. Retry by failing fit: only validate runs. This standard-library scheduler demonstrates dependency semantics; none of the four frameworks is installed or executed by this block.

</details>

## Declare infrastructure and protect secrets

Infrastructure as Code records the desired compute, network and access configuration in reviewable files. A Docker image packages an application filesystem and startup metadata; a container runs a process with isolation supplied by its runtime and host. Kubernetes schedules Pods, and a Deployment reconciles a desired replica count using a Pod template. A cloud managed-ML platform can operate training/serving jobs but does not choose a valid evaluation design for you.

The fixture checks the *meaning* of a desired-state declaration. It is an original manifest for this exercise, not accepted Kubernetes YAML. A secret reference names where a runtime should retrieve a credential. It should not embed the credential in a public image or repository. A production secret store additionally needs access rules, rotation and audit evidence.

```python
manifest = {"image_digest":"approved-demo-digest", "replicas":3,
            "secret_ref":"scoring-credential", "plaintext_secret":None}
assert manifest["image_digest"] and manifest["secret_ref"]
assert manifest["plaintext_secret"] is None
ready_replicas = 1
missing = max(0,manifest["replicas"]-ready_replicas)
assert missing == 2
print("desired",manifest["replicas"],"additional ready replicas needed",missing)
```

**Exercise.** Change desired replicas to 1. How many are missing? If the credential rotates, should you publish it in a new source commit? Name the difference between requesting a desired state and observing healthy replicas.

<details><summary>Worked answer and retry</summary>

Zero are missing. Update the protected runtime reference/value under its access policy, without publishing the secret. Desired state expresses a target; health observations show progress and readiness. Retry with desired 5 and ready 2: three are missing. No Docker engine, Kubernetes cluster or cloud resource is created by this exercise.

</details>

## Route healthy traffic and degrade explicitly

A health check distinguishes a process that is alive from a model ready to score. A load balancer chooses among ready replicas; rate limiting controls admitted arrivals. Autoscaling changes desired replicas from a demand signal with finite capacity and delay. Graceful degradation returns a declared baseline or review state when a dependency fails, rather than inventing a model score. A blue-green deployment switches between two prepared environments; champion-challenger evaluation compares candidates under matched evidence before changing the approved version.

```python
from math import ceil
ready = {"blue-0":True,"blue-1":False,"blue-2":True}
load_qps, capacity_qps, target_utilization = 30, 20, .75
required = ceil(load_qps/(capacity_qps*target_utilization))
assert required == 2
limit, accepted = 2, []
healthy = [name for name,ok in ready.items() if ok]
for request in range(3):
    if len(accepted) < limit:
        accepted.append(healthy[len(accepted)%len(healthy)])
assert accepted == ["blue-0","blue-2"]
def result(model_ready):
    return {"status":"scored","version":"v1"} if model_ready else {"status":"manual-review","reason":"model unavailable"}
assert result(False)["status"] == "manual-review"
active = "blue"
green_ready, challenger_error, champion_error = True, .08, .10
if green_ready and challenger_error < champion_error:
    active = "green"
assert active == "green"
print("required replicas",required,"accepted",len(accepted),"deferred",3-len(accepted),"active",active)
```

**Exercise.** At 45 requests/s, how many desired replicas are needed? With green_ready false, which environment remains active? Why should the manual-review response stay outside automated-score metrics?

<details><summary>Worked answer and retry</summary>

Three replicas are requested by the ideal formula; real measurements and startup delay still matter. Blue remains active. A manual-review disposition has no model prediction and must retain its own status/coverage denominator. Retry with both blue-0 and blue-2 unready: a real router must avoid indexing an empty pool and return the declared fallback/rejection. Change the fixture to test `result(False)` as the fallback. This is a deterministic routing simulation, not a network load test.

</details>

## Batch, stream and invoke a short-lived handler

Dynamic batching collects arrivals until a size limit or maximum wait expires. It can improve arithmetic throughput while increasing waiting time. Streaming serving carries state across ordered events and needs replay/duplicate semantics. Serverless inference invokes a handler managed by a platform; cold start, concurrency, timeout and external state matter. The local handler below has the same deterministic input/output shape as such an invocation but does not start a cloud function.

```python
arrivals_ms, maximum_batch, maximum_wait_ms = [0,1,2,20], 3, 5
batches, current, started = [], [], None
for arrival in arrivals_ms:
    if current and (len(current)==maximum_batch or arrival-started > maximum_wait_ms):
        batches.append(current); current=[]
    if not current: started=arrival
    current.append(arrival)
if current: batches.append(current)
assert batches == [[0,1,2],[20]]
state, seen = {}, set()
for identity, key, value in [("a","north",2),("a","north",2),("b","north",3)]:
    if identity not in seen:
        seen.add(identity); state[key]=state.get(key,0)+value
assert state == {"north":5}
def handler(event):
    value=event["items"]
    if type(value) is not int or value<0: return {"status":"reject"}
    return {"minutes":3+1.5*value}
assert handler({"items":4}) == {"minutes":9.0}
print("batches",batches,"stream total",state["north"],"handler",handler({"items":2}))
```

**Exercise.** Change maximum_batch to 2. What grouping results? Change event b to value 5; what total results? Why is this handler's local call insufficient evidence of cold-start latency?

<details><summary>Worked answer and retry</summary>

Groups become [0,1], [2], [20]; north becomes 7. A local call does not initialize a managed runtime or include scheduling/network startup. Retry by passing items as string "4": the handler rejects it. A deployed batcher must run a timeout event even when no further request arrives; this fixture flushes pending items when the input ends.

</details>

## Reduce a teacher, prune a weight and compile a callable

Knowledge distillation fits a student to a teacher's outputs or distributions under a declared objective. Here a teacher combines three linear components; a two-parameter student can represent the same function. Pruning sets selected weights to zero; its predictive error and realized speed depend on which weights and runtime are used. Model compilation transforms a graph for a runtime and may impose shape/startup constraints. Python's compile below illustrates code preparation only, and is explicitly not a model-compiler or GPU benchmark. GPU serving places supported inference operations on an accelerator while a host handles request parsing and transfers. Warm up the exact model and shapes, synchronize measured device work, and report transfer-inclusive latency, memory and throughput under representative batching. A CPU result cannot establish these GPU properties.

```python
def teacher(x): return 2*x + .5*x + 1
slope = teacher(1)-teacher(0); intercept=teacher(0)
def student(x): return slope*x+intercept
assert all(abs(student(x)-teacher(x))<1e-12 for x in [-2,0,3])
weights=[2.,.01]
pruned=[w if abs(w)>=.1 else 0. for w in weights]
x=[3.,4.]
predict=lambda w:sum(a*b for a,b in zip(w,x))
assert abs(predict(weights)-predict(pruned)) < .05
code=compile("2.5*x+1", "<student-expression>", "eval")
assert eval(code,{"__builtins__":{}},{"x":4}) == student(4)
print("student",slope,intercept,"pruning output change",round(abs(predict(weights)-predict(pruned)),3))
```

**Exercise.** Raise the second weight from .01 to .2. Is it pruned? What changed output discrepancy results? Would an accurate two-parameter student prove faster GPU inference?

<details><summary>Worked answer and retry</summary>

The .2 weight remains, so discrepancy is zero. Accuracy alone provides no hardware latency evidence. Retry with a pruning threshold 3: both weights become zero, badly changing the output. GPU serving and native model compilation require hardware/runtime measurements; this case supplies conceptual orientation for those objectives.

</details>

## Select benchmarks and compare research records

For an algorithm claim, choose a task-relevant benchmark, a valid split, metric, baseline and budget *before* opening its final outcomes. A literature review synthesizes evidence around a question rather than listing titles. For the question "what can support trust in a reported algorithm?", compare an algorithm/system account with a study of research practice: Brin and Page (1998) describe link-based ranking and a search prototype; Pineau et al. (2021) describe a conference reproducibility program. These are different kinds of evidence and do not establish that either intervention universally improves prediction accuracy.

Create a matrix with question, method, evaluated population, available artifacts and limitation. Read the linked abstract and Section 2.1 of the first paper; use the [existing paper-reading exercise](subject-transfer-workshop.md#transfer-k41) for the second paper. Emerging methods should receive the same claim/method/limit treatment: compare the [score, denoising and flow-velocity workshop](advanced-depth-workshop.md#flow-score) with its cited original papers; distinguish their training targets before comparing benchmarks.

```python
candidates=[{"name":"random-row","site_overlap":True,"task":"ranking"},
            {"name":"new-site","site_overlap":False,"task":"ranking"},
            {"name":"other-task","site_overlap":False,"task":"regression"}]
eligible=[r["name"] for r in candidates if not r["site_overlap"] and r["task"]=="ranking"]
assert eligible == ["new-site"]
records={"Brin1998":{"kind":"algorithm/system","population":"web prototype"},
         "Pineau2021":{"kind":"research-practice program","population":"conference initiative"}}
assert records["Brin1998"]["kind"] != records["Pineau2021"]["kind"]
print("eligible benchmark",eligible[0],"distinct evidence types",len({r["kind"] for r in records.values()}))
```

**Exercise.** If the intended deployment is the same known site, does rejecting every same-site benchmark follow automatically? What extra information is needed? Explain why a title match does not establish a source supports an accuracy claim.

<details><summary>Worked answer and retry</summary>

The split must represent the intended deployment, including time/entity dependence. A new-site policy is required for a new-site claim, not every possible task. Read methods/population/results and identify the actual supported claim. Retry by setting every candidate task to regression: none satisfies the declared ranking task. An empty eligible set requires a new benchmark, not selecting an invalid one.

</details>

## Implement a published graph-ranking mechanism

Brin and Page's 1998 Section 2.1.1 describes PageRank through incoming ranks divided by outgoing-link counts and a damping term. We implement its normalized random-surfer form: r_new(j)=(1-d)/N + d times the incoming probability mass. Our three-node graph has no dangling nodes; dangling-node redistribution would need an explicit rule in a general implementation. The source's displayed constant uses a different rank-scale convention; we explicitly keep total probability one. This reproduces a bounded algorithmic mechanism, not the paper's Web system or retrieval-quality results.

```python
links={0:[1],1:[2],2:[0,1]}
n=len(links); d=.85; ranks=[1/n]*n
for step in range(1000):
    updated=[(1-d)/n]*n
    for source,destinations in links.items():
        for destination in destinations:
            updated[destination] += d*ranks[source]/len(destinations)
    if max(abs(a-b) for a,b in zip(updated,ranks)) < 1e-12:
        ranks=updated; break
    ranks=updated
assert abs(sum(ranks)-1)<1e-12
assert ranks[1] > ranks[2] > ranks[0]
print("normalized ranks",[round(x,6) for x in ranks])
```

**Exercise.** Set d=0 before running. What ranks result and why? Replace links with a directed three-cycle; which symmetry should the output preserve?

<details><summary>Worked answer and retry</summary>

At d=0 every rank is 1/3 because all mass comes from uniform restarts. A symmetric three-cycle also gives equal ranks from uniform initialization. Retry with d=.5 in the original graph and verify positivity, mass conservation and ordering before comparing rank values. Finite checks do not prove the implementation handles dangling nodes, invalid edges or all graph sizes.

</details>

## Sources and scope

Primary sources opened on 2026-12-03: [Airflow Dags](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html), [Dagster assets](https://dagster.io/docs/guides/build/assets), [Kubeflow Pipelines overview](https://www.kubeflow.org/docs/components/pipelines/overview/), [Prefect flows](https://www.prefect.io/docs/v3/concepts/flows), [Docker container concepts](https://docs.docker.com/learn/content/what-is-a-container/), [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), [Brin and Page 1998, Section 2.1.1](https://snap.stanford.edu/class/cs224w-readings/Brin98Anatomy.pdf), and [Pineau et al. 2021 abstract](https://jmlr.org/papers/v22/20-303.html).

All code and fixtures above are original standard-library educational examples. The framework/cloud descriptions are conceptual, with no claimed vendor runtime execution. Distinct concrete labs cover [HTTP/gRPC](../27-model-deployment-and-serving/transport-contract.md), [DVC/MLflow](../26-mlops-and-machine-learning-engineering/local-tracking.md), [replay and recovery](../projects/operations/README.md), and [real worker processes](../29-distributed-and-scalable-machine-learning/distributed-training-lab.md).


## Connection to the shared call project

Reconstruct which version served a request by checking its artifact digest and response version. A fresh request never learns new preprocessing constants.

From the course folder, run `python projects/pre-call/course_cases.py reload`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
