# Serve one estimate over HTTP and gRPC

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** How can the receiving service distinguish an invalid request from a valid low score? Use [the data in lesson 27.3](03-serving-models-via-apis/README.md#lesson-27-3-step-4) and [its worked reasoning](03-serving-models-via-apis/README.md#lesson-27-3-step-5) to make a prediction. After the lab, [trace the application response](03-serving-models-via-apis/README.md#lesson-27-3-step-7) and [try the lesson exercise](03-serving-models-via-apis/README.md#lesson-27-3-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

A packing desk estimates 3 minutes per order plus 1.5 minutes per item. One client sends JSON to an HTTP endpoint. A second client sends a typed protobuf message over gRPC. Both must produce 9 minutes for a four-item order. A caller must present a credential with permission to score an order. The complete [Python lab](transport-contract.py) starts both real servers on local ephemeral ports, checks responses and closes them.

## Run and inspect the two requests

Use the separate environment from the [verification instructions](../docs/verify.md). Install the [service and tracking dependencies](../docs/local-tracking-requirements.txt) in it, then use its interpreter for the command below.

```bash
python 27-model-deployment-and-serving/transport-contract.py
```

| Contract | HTTP | gRPC |
|---|---|---|
| Operation | POST /estimate | Unary call /orders.Duration/Estimate |
| Input | JSON object with an integer items field, 0 to 100 inclusive | Serialized Int32Value with the same permitted range |
| Successful result | JSON object with a minutes field and HTTP 200 | Serialized DoubleValue and RPC status OK |
| Four-item result | 9.0 | 9.0 |

FastAPI validates the JSON object before the handler computes an estimate. A quoted string such as "4" violates this strict schema even when it looks numeric. The gRPC serializer and deserializer operate on the declared protobuf types. A legal integer representation can still be outside the business range: the handler checks the limit before scoring. The client sets a five-second timeout. [FastAPI reference](https://fastapi.tiangolo.com/) · [gRPC Python service and client tutorial](https://grpc.io/docs/languages/python/basics/)

## Separate identity from permission

The lab generates two short-lived credentials for the exercise. One represents an identity permitted to score. The second represents a recognized read-only identity. HTTP uses the Authorization header; gRPC uses request metadata. Both services look up the caller's permitted action before returning an estimate. This local practice server uses loopback transport with no TLS and a temporary in-memory permission rule. A network deployment would need protected transport and managed credential and policy lifecycles. [FastAPI security reference](https://fastapi.tiangolo.com/reference/security/) · [gRPC authentication](https://grpc.io/docs/guides/auth/)

**Try it.** Predict the outcomes for four requests before running the program. Send 100 items with the scoring credential, 101 with that credential, four with an unrecognized credential, and four with the read-only credential. Which failures would happen again if the client retried the same request unchanged?

<details><summary>Worked solution</summary>

100 gives **153 minutes** on both transports. 101 is a valid integer with an invalid domain value, producing HTTP **422** or gRPC **INVALID_ARGUMENT**. The unrecognized credential produces **401** or **UNAUTHENTICATED**. The recognized identity without scoring permission produces **403** or **PERMISSION_DENIED**. In each failing case the client must correct the request or establish the proper permission. A blind retry does neither.

</details>

**Fresh retry.** Compare an empty order and a two-item order. The fixed three-minute cost still applies to an empty order, so the results are 3 and 6 minutes. Finally, send a valid four-item request after a rejected request. The test verifies a fresh success and leaves both services shut down.

[Serving models via APIs](03-serving-models-via-apis/README.md)


## Connection to the shared call project

First compare valid input and output meanings across transports. The shared browser uses JSON over HTTP with a whole contact count or null and a string channel. Errors must also have a defined representation.

From the course folder, run `python projects/pre-call/course_cases.py schema`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
