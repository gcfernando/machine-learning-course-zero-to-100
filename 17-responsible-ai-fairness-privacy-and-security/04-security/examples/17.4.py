allowed_tools = {"read_public_record"}
requests = [{"tool":"read_public_record","record":"demo"}, {"tool":"send_private_record","record":"demo"}]
for request in requests:
    permitted = request["tool"] in allowed_tools and request["record"] == "demo"
    print(request["tool"], permitted)
