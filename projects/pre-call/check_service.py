"""Exercise the actual loopback endpoint with frozen numeric artifact."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import statistics
import tempfile
import threading
import time
from urllib.error import HTTPError
from urllib.request import Request,urlopen
from service import ROOT, create_server, predict, trusted_load

def request(url,body=None,raw=None):
    if body is not None:
        raw=json.dumps(body).encode()
    message=Request(url,data=raw,headers={'Content-Type':'application/json'})
    started=time.perf_counter()
    try:
        with urlopen(message,timeout=5) as response:
            status=response.status
            payload=json.load(response)
    except HTTPError as error:
        status=error.code
        payload=json.load(error)
    return status,payload,(time.perf_counter()-started)*1000

def main():
    digest=(ROOT/'evidence/approved-digest.txt').read_text().strip()
    artifact=trusted_load(ROOT/'evidence/approved-model.json',digest)
    server=create_server(artifact)
    thread=threading.Thread(target=server.serve_forever,daemon=True)
    thread.start()
    base=f'http://127.0.0.1:{server.server_port}'
    cases=[]
    try:
        assert request(base+'/health')[0]==200
        for count in [None,0,1,3,6,9]:
            for channel in ['phone','email','unknown']:
                body=dict(schema='pre-call-v1',prior_contacts=count,channel=channel)
                status,actual,elapsed=request(base+'/predict',body)
                assert status==200 and actual==predict(artifact,body)
                cases.append(dict(input=body,output=actual,elapsed_ms=elapsed))
        for bad in [{},[],dict(schema='wrong',prior_contacts=1,channel='phone'),
                    dict(schema='pre-call-v1',prior_contacts=-1,channel='phone'),
                    dict(schema='pre-call-v1',prior_contacts=True,channel='phone'),
                    dict(schema='pre-call-v1',prior_contacts=1.5,channel='phone'),
                    dict(schema='pre-call-v1',prior_contacts=1,channel='')]:
            assert request(base+'/predict',bad)[0]==400
        assert request(base+'/predict',raw=b'{broken')[0]==400
        assert request(base+'/missing',{})[0]==404
        body=dict(schema='pre-call-v1',prior_contacts=3,channel='phone')
        original=request(base+'/predict',body)[1]
        # An unapproved candidate cannot replace the serving artifact.
        with tempfile.TemporaryDirectory() as work:
            bad_path=Path(work)/'candidate.json'
            bad_path.write_text(json.dumps(dict(artifact,schema='future-v9')))
            try:
                server.artifact=trusted_load(bad_path,digest)
                raise AssertionError('unapproved candidate loaded')
            except ValueError:
                pass
            assert request(base+'/predict',body)[1]==original
            # Also reject an incompatible schema even when its digest matches.
            try:
                trusted_load(bad_path,hashlib.sha256(bad_path.read_bytes()).hexdigest())
                raise AssertionError('incompatible candidate loaded')
            except ValueError:
                pass
        server.artifact=trusted_load(ROOT/'evidence/approved-model.json',digest)
        assert request(base+'/predict',body)[1]==original
        with ThreadPoolExecutor(max_workers=4) as executor:
            responses=list(executor.map(lambda _:request(base+'/predict',body),range(40)))
        assert all(status==200 and value==original for status,value,_ in responses)
        latencies=sorted(elapsed for _,_,elapsed in responses)
        report=dict(status='passed',artifact_sha256=digest,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            service_sha256=hashlib.sha256((ROOT/'service.py').read_bytes()).hexdigest(),
            checks=['health','18_http_parity_cases','invalid_fields','malformed_json','unknown_route',
                'candidate_digest_rejection','incompatible_schema_rejection','approved_reload','rollback_parity','40_concurrent_requests'],
            http_cases=cases,timing=dict(requests=40,workers=4,units='milliseconds',median=statistics.median(latencies),
                p95=latencies[37],maximum=max(latencies),scope='loopback HTTP on build machine'),
            acceptance=dict(predeclared_local_smoke_timeout_ms=5000,all_within_timeout=all(v<5000 for v in latencies)))
        (ROOT/'evidence/service-report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({k:v for k,v in report.items() if k!='http_cases'},indent=2))
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

if __name__=='__main__':
    main()
