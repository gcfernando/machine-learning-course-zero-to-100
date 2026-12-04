from line_profiler import LineProfiler

def double(value):
    result = value * 2
    return result

profiler = LineProfiler(double)
assert profiler.runcall(double, 4) == 8
timings = profiler.get_stats().timings
assert len(timings) == 1
assert all(hits > 0 for entries in timings.values() for _, hits, _ in entries)
print("line timings captured", len(timings))
