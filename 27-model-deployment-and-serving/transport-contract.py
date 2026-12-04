"""Exercise the same scoring contract through real local HTTP and gRPC calls."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hmac
import json
import secrets
import socket
import threading
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from fastapi import FastAPI, Header, HTTPException
from google.protobuf.wrappers_pb2 import DoubleValue, Int32Value
import grpc
from pydantic import BaseModel, Field
import uvicorn


class Order(BaseModel):
    items: int = Field(strict=True, ge=0, le=100)


def minutes(items):
    return 3.0 + 1.5 * items


def authorized(supplied, expected):
    return hmac.compare_digest(supplied.encode("utf-8"), ("Bearer " + expected).encode("utf-8"))


@contextmanager
def http_endpoint(token, readonly_token):
    app = FastAPI()

    @app.post("/estimate")
    def estimate(order: Order, authorization: str = Header(default="")):
        if authorized(authorization, readonly_token):
            raise HTTPException(status_code=403, detail="scoring permission required")
        if not authorized(authorization, token):
            raise HTTPException(status_code=401, detail="credentials required")
        return {"minutes": minutes(order.items)}

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(app, log_level="error", access_log=False))
        thread = threading.Thread(target=server.run, kwargs={"sockets":[sock]}, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + 15
            while not server.started:
                if not thread.is_alive() or time.monotonic() >= deadline:
                    raise RuntimeError("local HTTP service did not start")
                time.sleep(.02)
            yield f"http://127.0.0.1:{port}/estimate"
        finally:
            server.should_exit = True
            thread.join(10)
            assert not thread.is_alive()


def request_http(url, items, token):
    request = Request(url, data=json.dumps({"items":items}).encode(),
                      headers={"Content-Type":"application/json","Authorization":"Bearer "+token})
    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.load(response)["minutes"]
    except HTTPError as error:
        return error.code, None


@contextmanager
def rpc_endpoint(token, readonly_token):
    def estimate(request, context):
        metadata = dict(context.invocation_metadata())
        if authorized(metadata.get("authorization",""), readonly_token):
            context.abort(grpc.StatusCode.PERMISSION_DENIED, "scoring permission required")
        if not authorized(metadata.get("authorization",""), token):
            context.abort(grpc.StatusCode.UNAUTHENTICATED, "credentials required")
        if not 0 <= request.value <= 100:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "items must be between zero and one hundred")
        return DoubleValue(value=minutes(request.value))

    with ThreadPoolExecutor(max_workers=2) as workers:
        server = grpc.server(workers)
        handler = grpc.unary_unary_rpc_method_handler(estimate, request_deserializer=Int32Value.FromString,
                                                       response_serializer=DoubleValue.SerializeToString)
        server.add_generic_rpc_handlers((grpc.method_handlers_generic_handler("orders.Duration", {"Estimate":handler}),))
        port = server.add_insecure_port("127.0.0.1:0")
        server.start()
        try:
            with grpc.insecure_channel(f"127.0.0.1:{port}") as channel:
                yield channel.unary_unary("/orders.Duration/Estimate", request_serializer=Int32Value.SerializeToString,
                                          response_deserializer=DoubleValue.FromString)
        finally:
            server.stop(0).wait()


if __name__ == "__main__":
    token = secrets.token_urlsafe(24)
    readonly_token = secrets.token_urlsafe(24)
    with http_endpoint(token, readonly_token) as url, rpc_endpoint(token, readonly_token) as rpc:
        for items, expected in [(0,3.), (2,6.), (4,9.), (100,153.)]:
            assert request_http(url,items,token) == (200,expected)
            assert rpc(Int32Value(value=items),metadata=(("authorization","Bearer "+token),),timeout=5).value == expected
        for items, credential, http_status, rpc_status in [(101,token,422,grpc.StatusCode.INVALID_ARGUMENT),
                (4,"invalid",401,grpc.StatusCode.UNAUTHENTICATED), (4,readonly_token,403,grpc.StatusCode.PERMISSION_DENIED)]:
            assert request_http(url, items, credential)[0] == http_status
            try:
                rpc(Int32Value(value=items), metadata=(("authorization","Bearer "+credential),),timeout=5)
            except grpc.RpcError as error:
                assert error.code() == rpc_status
            else:
                raise AssertionError("invalid request unexpectedly succeeded")
        assert request_http(url,"4",token)[0] == 422
        assert request_http(url,4,token) == (200,9.)
        assert rpc(Int32Value(value=4), metadata=(("authorization","Bearer "+token),), timeout=5).value == 9.
    print("PASS HTTP and gRPC agree on four orders; schema and credential errors and valid retry verified")
