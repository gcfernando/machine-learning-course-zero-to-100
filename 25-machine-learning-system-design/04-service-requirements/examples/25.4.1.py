from queue import Queue,Full
qps, service_seconds = 40.,.05
print("mean concurrency",qps*service_seconds)
queue = Queue(maxsize=2)
for task in ["A","B","C"]:
    try:
        queue.put_nowait(task)
        print(task,"queued")
    except Full:
        print(task,"defer with retry status")
print("worker ideal qps",1/service_seconds)
