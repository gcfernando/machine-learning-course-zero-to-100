"""In-process teaching mock of a bounded read-only MCP tool exchange."""
TOOL={"name":"lesson_lookup","description":"Look up one synthetic lesson title",
      "inputSchema":{"type":"object","properties":{"lesson":{"type":"integer"}},
                     "required":["lesson"],"additionalProperties":False}}
LESSONS={0:"Start here",7:"Data cleaning",32:"Your first program"}

def exchange(message,allowed,elapsed_ms,deadline_ms=50):
    ident=message.get("id")
    def error(code,reason):
        return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":reason}}
    if elapsed_ms>deadline_ms:
        return error(-32001,"mock deadline exceeded")
    if message.get("jsonrpc")!="2.0" or ident is None:
        return error(-32600,"invalid request")
    if message.get("method")=="tools/list":
        return {"jsonrpc":"2.0","id":ident,"result":{"tools":[TOOL]}}
    if message.get("method")!="tools/call":
        return error(-32601,"method unavailable")
    params=message.get("params",{})
    if params.get("name")!="lesson_lookup" or not allowed:
        return error(-32002,"permission denied")
    args=params.get("arguments",{})
    if not isinstance(args,dict) or set(args)!={"lesson"} or type(args["lesson"]) is not int:
        return error(-32602,"invalid arguments")
    title=LESSONS.get(args["lesson"],"No synthetic record")
    return {"jsonrpc":"2.0","id":ident,"result":{"content":[{"type":"text","text":title}]}}

if __name__=="__main__":
    print(exchange({"jsonrpc":"2.0","id":1,"method":"tools/list"},True,1))
    request={"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"lesson_lookup","arguments":{"lesson":7}}}
    assert exchange(request,True,2)["result"]["content"][0]["text"]=="Data cleaning"
    for permitted,elapsed,expected in [(False,1,-32002),(True,51,-32001)]:
        response=exchange(request,permitted,elapsed)
        assert response["error"]["code"]==expected
        print(response)
    request["params"]["arguments"]={"lesson":"7"}
    assert exchange(request,True,1)["error"]["code"]==-32602
    print("PASS read-only lookup, permission denial, simulated deadline and invalid arguments")
