"""Two real local worker processes, synchronous gradients and crash/restart parity."""
from pathlib import Path
import multiprocessing as mp
from time import perf_counter
from tempfile import TemporaryDirectory
import hashlib,json,os,sys
import numpy as np
ROOT=Path(__file__).resolve().parent

def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True).encode()).hexdigest()

def worker(connection,rank,x,y):
    try:
        connection.send(dict(rank=rank,pid=os.getpid(),rows=len(y)))
        while True:
            command=connection.recv()
            if command['op']=='stop':break
            if command['op']=='crash':os._exit(7)
            if command['op']!='gradient':raise ValueError('unknown worker command')
            weights=np.asarray(command['weights'])
            gradient_sum=2*x.T@(x@weights-y)
            connection.send(dict(rank=rank,count=len(y),gradient_sum=gradient_sum.tolist()))
    except EOFError:pass
    finally:connection.close()

class Workers:
    def __init__(self,x,y):
        context=mp.get_context('spawn');self.connections=[];self.processes=[];self.identities=[]
        indices=np.array_split(np.arange(len(y)),2)
        for rank,ids in enumerate(indices):
            parent,child=context.Pipe();process=context.Process(target=worker,args=(child,rank,x[ids],y[ids]))
            process.start();child.close();self.connections.append(parent);self.processes.append(process)
        for connection in self.connections:
            if not connection.poll(15):raise TimeoutError('worker start deadline')
            self.identities.append(connection.recv())
    def gradient(self,weights):
        for c in self.connections:c.send(dict(op='gradient',weights=weights.tolist()))
        messages=[]
        for c in self.connections:
            if not c.poll(15):raise TimeoutError('worker gradient deadline')
            messages.append(c.recv())
        assert sorted(m['rank'] for m in messages)==[0,1]
        total=sum(m['count'] for m in messages)
        return np.sum([m['gradient_sum'] for m in messages],axis=0)/total
    def close(self):
        for c in self.connections:
            try:c.send(dict(op='stop'))
            except (BrokenPipeError,EOFError,OSError):pass
            c.close()
        for p in self.processes:
            p.join(3)
            if p.is_alive():p.terminate();p.join(3)
    def __enter__(self):return self
    def __exit__(self,*args):self.close()

def main():
    rng=np.random.default_rng(2901);feature=rng.normal(size=80);x=np.column_stack([np.ones(80),feature]);y=3+2*feature
    # These are full-batch gradient steps;sampling is fixed andrequires no mutable RNG state.
    rate=.1;steps=50;data_hash=digest(dict(x=x.tolist(),y=y.tolist()));start=np.zeros(2)
    serial=start.copy();serial_trace=[];begin=perf_counter()
    for _ in range(steps):serial-=rate*(2*x.T@(x@serial-y)/len(y));serial_trace.append(serial.copy())
    serial_seconds=perf_counter()-begin
    messages=[];start_time=perf_counter()
    with Workers(x,y) as pool:
        identities=pool.identities;w=start.copy()
        for step in range(steps):
            g=pool.gradient(w);messages.append(g.tolist());w-=rate*g
            assert np.allclose(w,serial_trace[step],rtol=0,atol=1e-12)
        uninterrupted=w.copy()
    parallel_seconds=perf_counter()-start_time
    with TemporaryDirectory() as directory:
        checkpoint=Path(directory)/'committed.json'
        with Workers(x,y) as pool:
            w=start.copy()
            for _ in range(20):w-=rate*pool.gradient(w)
            state=dict(schema='two-process-linear-v1',completed_step=20,weights=w.tolist(),learning_rate=rate,ranks=[0,1],data_sha256=data_hash,optimizer='full-batch-gradient-descent')
            payload=json.dumps(state,sort_keys=True).encode();checkpoint.write_bytes(payload);approved=hashlib.sha256(payload).hexdigest()
            # Simulate a real abrupt rank failure after the complete checkpoint commit.
            pool.connections[0].send(dict(op='crash'));pool.processes[0].join(3)
            assert pool.processes[0].exitcode==7
            detected=False
            try:pool.gradient(w)
            except (EOFError,BrokenPipeError,OSError,TimeoutError):detected=True
            assert detected
        def load():
            raw=checkpoint.read_bytes()
            if hashlib.sha256(raw).hexdigest()!=approved:raise ValueError('unapproved checkpoint bytes')
            s=json.loads(raw)
            if s['schema']!='two-process-linear-v1' or s['ranks']!=[0,1] or s['data_sha256']!=data_hash:raise ValueError('incompatible checkpoint contract')
            return s
        saved=load();resumed=np.array(saved['weights'])
        with Workers(x,y) as pool:
            restarted_pids=[r['pid'] for r in pool.identities]
            for _ in range(saved['completed_step'],steps):resumed-=saved['learning_rate']*pool.gradient(resumed)
        assert np.allclose(resumed,uninterrupted,rtol=0,atol=1e-12)
        checkpoint.write_bytes(payload+b'corrupted')
        try:load()
        except ValueError:corrupt_rejected=True
        else:raise AssertionError('corruption accepted')
        checkpoint.write_bytes(payload);assert load()==saved
    # Fresh transfer:uneven worker batch sizes must reproduce one serial update.
    with Workers(x[:79],y[:79]) as pool:
        observed=start-rate*pool.gradient(start)
        expected=start-rate*(2*x[:79].T@(x[:79]@start-y[:79])/79)
        assert np.allclose(observed,expected,rtol=0,atol=1e-12)
        uneven_counts=[r['rows'] for r in pool.identities]
    output=ROOT/'distributed-evidence';output.mkdir(exist_ok=True)
    report=dict(environment=sys.version,processes=identities,restarted_worker_pids=restarted_pids,training_rows=80,steps=steps,learning_rate=rate,serial_weights=serial.tolist(),parallel_weights=uninterrupted.tolist(),resumed_weights=resumed.tolist(),max_serial_parallel_difference=float(np.max(abs(serial-uninterrupted))),mse=float(np.mean((x@resumed-y)**2)),serial_seconds=serial_seconds,spawn_train_shutdown_seconds=parallel_seconds,gradient_payload_float64_bytes_per_step=2*2*8,payload_scope='numeric gradient arrays only,excludes pipe serialization/control messages',worker_crash_detected=detected,corrupt_checkpoint_rejected=corrupt_rejected,uneven_worker_rows=uneven_counts,uneven_update_matches_serial=True,data_sha256=data_hash,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (output/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))

if __name__=='__main__':main()
