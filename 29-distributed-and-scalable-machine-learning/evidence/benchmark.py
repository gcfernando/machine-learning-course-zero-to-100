"""Bounded local benchmark and simulated complete-step checkpoint recovery."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median
from time import perf_counter
from tempfile import TemporaryDirectory
import tracemalloc,json,hashlib,sys
CH=Path(__file__).resolve().parents[1]
values=list(range(20000));chunks=[values[:10000],values[10000:]]
expected=sum(values);measurements=[]
for workers in [1,2]:
    timings=[];tracemalloc.start()
    for _ in range(5):
        start=perf_counter()
        if workers==1:result=sum(sum(part) for part in chunks)
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:result=sum(pool.map(sum,chunks))
        timings.append(perf_counter()-start)
        assert result==expected
    current,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
    measurements.append(dict(workers=workers,median_seconds=median(timings),all_seconds=timings,python_traced_peak_bytes=peak,result=result))
# A complete simulated collective step is committed only after both ranks contribute.
rank_gradients={0:[1.,2.],1:[3.,4.]};widths={len(g) for g in rank_gradients.values()};assert widths=={2}
gradient=[sum(v)/2 for v in zip(*rank_gradients.values())]
initial=[1.,1.];rate=.1
step=lambda w:[a-rate*g for a,g in zip(w,gradient)]
state=dict(schema='two-rank-v1',step=1,ranks=[0,1],weight=step(initial),rate=rate)
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'checkpoint.json';payload=json.dumps(state,sort_keys=True).encode();path.write_bytes(payload)
    approved=hashlib.sha256(payload).hexdigest()
    def load():
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=approved:raise ValueError('checkpoint checksum mismatch')
        candidate=json.loads(raw)
        if candidate['schema']!='two-rank-v1' or candidate['ranks']!=[0,1]:raise ValueError('incomplete checkpoint ownership')
        return candidate
    restored=load();resumed=step(restored['weight']);continuous=step(step(initial));assert resumed==continuous
    path.write_bytes(payload+b'corrupted')
    try:load()
    except ValueError:corrupt_rejected=True
    else:raise AssertionError('corrupt checkpoint accepted')
    path.write_bytes(payload);assert load()==state
report=dict(environment=sys.version,scope='local threaded sum and simulated two-rank checkpoint',measurements=measurements,modeled_float64_gradient_payload_bytes=2*2*8,network_measurement='none',checkpoint=dict(resumed=resumed,continuous=continuous,corrupt_rejected=corrupt_rejected,approved_sha256=approved))
(CH/'evidence/benchmark-report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
