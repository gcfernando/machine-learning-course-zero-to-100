cache = {"value":.7,"created":10,"model":"v1"}
now, ttl, active_model = 12,3,"v1"
usable = now-cache["created"]<=ttl and cache["model"]==active_model
print(usable)
print("route", "cache" if usable else "fresh prediction")
