frames = list(range(8))
sampled = frames[::2]
event_frames = {1,3}
print(sampled)
print("event observed",bool(set(sampled)&event_frames))
