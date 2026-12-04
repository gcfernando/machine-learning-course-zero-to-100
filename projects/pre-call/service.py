"""Loopback HTTP serving for the frozen numerical pre-call artifact."""
import argparse
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SCHEMA='pre-call-v1'

def sigmoid(value):
    return 1/(1+math.exp(-value)) if value>=0 else math.exp(value)/(1+math.exp(value))

def predict(artifact,request):
    if artifact['schema']!=SCHEMA:
        raise ValueError('incompatible artifact schema')
    if not isinstance(request,dict) or set(request)!={'schema','prior_contacts','channel'} or request['schema']!=SCHEMA:
        raise ValueError('Expected pre-call-v1 schema, prior_contacts and channel')
    count=request['prior_contacts']
    if count is not None and (type(count) is not int or count<0 or count>1000000):
        raise ValueError('prior_contacts must be an integer from zero to one million, or null')
    channel=request['channel']
    if not isinstance(channel,str) or not channel or len(channel)>80:
        raise ValueError('channel must be nonempty text of at most 80 characters')
    value=artifact['median'] if count is None else count
    values=[(value-artifact['mean'])/artifact['scale']]+[float(channel==c) for c in artifact['categories']]
    score=sum(c*v for c,v in zip(artifact['coefficients'],values))+artifact['intercept']
    probability=sigmoid(artifact['calibration_coefficient']*score+artifact['calibration_intercept'])
    return dict(probability_subscribed=probability,contact=probability>=artifact['threshold'],
        version=artifact['version'],unknown_channel=channel not in artifact['categories'])

def trusted_load(path,digest):
    payload=Path(path).read_bytes()
    if hashlib.sha256(payload).hexdigest()!=digest:
        raise ValueError('artifact digest mismatch')
    artifact=json.loads(payload)
    required={'schema','version','median','mean','scale','categories','coefficients','intercept','calibration_coefficient','calibration_intercept','threshold'}
    if set(artifact)!=required or artifact['schema']!=SCHEMA:
        raise ValueError('incompatible artifact')
    numeric=['median','mean','scale','intercept','calibration_coefficient','calibration_intercept','threshold']
    if any(type(artifact[k]) not in (int,float) or not math.isfinite(artifact[k]) for k in numeric):
        raise ValueError('nonfinite artifact parameter')
    if artifact['scale']<=0 or not 0<=artifact['threshold']<=1:
        raise ValueError('invalid artifact scale or threshold')
    if not isinstance(artifact['categories'],list) or not artifact['categories'] or any(not isinstance(c,str) for c in artifact['categories']):
        raise ValueError('invalid category list')
    if len(set(artifact['categories']))!=len(artifact['categories']) or len(artifact['coefficients'])!=len(artifact['categories'])+1:
        raise ValueError('artifact width mismatch')
    if any(type(c) not in (int,float) or not math.isfinite(c) for c in artifact['coefficients']):
        raise ValueError('invalid coefficient')
    predict(artifact,dict(schema=SCHEMA,prior_contacts=None,channel='phone'))
    return artifact

def create_server(artifact,port=0):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):
            pass

        def respond(self,status,payload):
            body=json.dumps(payload).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type','application/json; charset=utf-8')
            self.send_header('Content-Length',str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path!='/health':
                self.respond(404,dict(error='unknown route'))
                return
            self.respond(200,dict(status='ready',version=self.server.artifact['version']))

        def do_POST(self):
            if self.path!='/predict':
                self.respond(404,dict(error='unknown route'))
                return
            try:
                raw_length=self.headers.get('Content-Length','')
                if not raw_length.isdigit() or not 1<=int(raw_length)<=4096:
                    raise ValueError('Content-Length must be 1 through 4096 bytes')
                self.connection.settimeout(3)
                body=self.rfile.read(int(raw_length))
                request=json.loads(body)
                result=predict(self.server.artifact,request)
            except (ValueError,TypeError,TimeoutError) as error:
                self.respond(400,dict(error=str(error),version=self.server.artifact['version']))
                return
            self.respond(200,result)
    server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    server.artifact=artifact
    return server

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--artifact',type=Path,default=ROOT/'evidence/approved-model.json')
    parser.add_argument('--digest',required=True)
    parser.add_argument('--port',type=int,default=8765)
    args=parser.parse_args()
    artifact=trusted_load(args.artifact,args.digest)
    with create_server(artifact,args.port) as server:
        print(f'Ready on http://127.0.0.1:{server.server_port}',flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__=='__main__':
    main()
