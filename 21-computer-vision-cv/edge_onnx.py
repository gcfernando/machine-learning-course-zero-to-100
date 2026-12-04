"""Fit a tiny synthetic image classifier,export ONNX,andverify a trusted CPU reload."""
from pathlib import Path
from time import perf_counter
from tempfile import TemporaryDirectory
from importlib.metadata import version
import hashlib,json,sys
import numpy as np
import onnx
import onnxruntime as ort
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
ROOT=Path(__file__).resolve().parent
SCHEMA='synthetic-bars-v1'

def image(kind,group):
    rng=np.random.default_rng(2100+group*2+kind)
    pixels=np.full((4,4),20.,dtype=float)
    if kind==0:pixels[:,1:3]=220.
    else:pixels[1:3,:]=220.
    pixels+=rng.normal(0,8,pixels.shape)
    return np.clip(np.round(pixels),0,255).astype(np.uint8)

def preprocess(images):
    array=np.asarray(images)
    if array.dtype!=np.uint8 or array.ndim!=3 or array.shape[1:]!=(4,4):raise ValueError('require batch of4x4uint8 grayscale images')
    return array.reshape(len(array),16).astype(np.float32)/np.float32(255)

def validate(features):
    if not isinstance(features,np.ndarray) or features.dtype!=np.float32 or features.ndim!=2 or features.shape[1]!=16 or not 1<=len(features)<=64:raise ValueError('require float32 batch1..64by16')
    if not np.isfinite(features).all() or np.any(features<0) or np.any(features>1):raise ValueError('pixels must be finite normalized values in[0,1]')

def trusted_session(payload,expected):
    if len(payload)>65536:raise ValueError('artifact exceeds educational size contract')
    if hashlib.sha256(payload).hexdigest()!=expected:raise ValueError('unapproved artifact checksum')
    graph=onnx.load_model_from_string(payload);onnx.checker.check_model(graph)
    props={p.key:p.value for p in graph.metadata_props}
    if props.get('input_schema')!=SCHEMA:raise ValueError('incompatible image schema')
    options=ort.SessionOptions();options.intra_op_num_threads=1;options.inter_op_num_threads=1
    session=ort.InferenceSession(payload,sess_options=options,providers=['CPUExecutionProvider'])
    if session.get_inputs()[0].name!='pixels':raise ValueError('unexpected input name')
    return session

def predict(session,features):
    validate(features);outputs=session.run(None,{'pixels':features});return outputs[0],outputs[1]

def latency(call,features,repeats=200):
    for _ in range(20):call(features)
    timings=[]
    for _ in range(repeats):
        start=perf_counter();call(features);timings.append((perf_counter()-start)*1000)
    return dict(batch_size=len(features),repeats=repeats,median_ms=float(np.median(timings)),p95_ms=float(np.quantile(timings,.95,method='linear')),quantile='NumPylinear',includes='inference call including validation for ONNX;excludes image preprocessing andtransport')

def main():
    images=[];labels=[];groups=[]
    for group in range(20):
        for kind in range(2):images.append(image(kind,group));labels.append(kind);groups.append(group)
    X=preprocess(images);y=np.array(labels);train=np.array(groups)<16;test=~train
    assert set(np.array(groups)[train]).isdisjoint(np.array(groups)[test])
    model=make_pipeline(StandardScaler(),LogisticRegression(C=1,random_state=21,max_iter=500)).fit(X[train],y[train])
    graph=convert_sklearn(model,initial_types=[('pixels',FloatTensorType([None,16]))],target_opset=17,options={id(model[-1]):{'zipmap':False}})
    graph.metadata_props.add(key='input_schema',value=SCHEMA)
    payload=graph.SerializeToString();approved=hashlib.sha256(payload).hexdigest()
    output=ROOT/'edge-evidence';output.mkdir(exist_ok=True);path=output/'bars.onnx';path.write_bytes(payload)
    start=perf_counter();session=trusted_session(path.read_bytes(),approved);load_ms=(perf_counter()-start)*1000
    expected=model.predict_proba(X[test]);pred,actual=predict(session,X[test]);max_error=float(np.max(abs(expected-actual)))
    assert np.allclose(expected,actual,atol=1e-5,rtol=1e-5) and np.array_equal(pred,model.predict(X[test]))
    correct=int(sum(pred==y[test]));reloaded=trusted_session(path.read_bytes(),approved)
    assert np.allclose(predict(reloaded,X[test])[1],actual,atol=1e-7)
    invalid=[X[test].astype(np.float64),X[test][:,:15],np.full((1,16),np.nan,dtype=np.float32),np.full((1,16),2,dtype=np.float32)]
    rejected=0
    for bad in invalid:
        try:predict(session,bad)
        except ValueError:rejected+=1
        else:raise AssertionError('invalid image tensor accepted')
    try:trusted_session(payload+b'corrupted',approved)
    except ValueError:checksum_rejected=True
    else:raise AssertionError('corruption accepted')
    candidate=onnx.load_model_from_string(payload);candidate.metadata_props[0].value='wrong-v99';wrong=candidate.SerializeToString()
    try:trusted_session(wrong,hashlib.sha256(wrong).hexdigest())
    except ValueError:schema_rejected=True
    else:raise AssertionError('wrong schema accepted')
    restored=trusted_session(payload,approved);assert np.array_equal(predict(restored,X[test])[0],pred)
    report=dict(environment=dict(python=sys.version,versions={p:version(p) for p in ['numpy','scipy','scikit-learn','onnx','onnxruntime','skl2onnx']}),source='original synthetic4x4bars',split=dict(train_groups=list(range(16)),final_groups=list(range(16,20)),train_images=int(train.sum()),final_images=int(test.sum())),schema=SCHEMA,onnx_opset=17,artifact_bytes=len(payload),artifact_sha256=approved,provider=session.get_providers(),max_probability_error=max_error,tolerance=1e-5,correct=correct,total=int(test.sum()),trusted_load_ms=load_ms,rejected_inputs=rejected,checksum_rejected=checksum_rejected,schema_rejected=schema_rejected,approved_recovery=True,benchmarks=dict(sklearn_single=latency(model.predict_proba,X[test][:1]),onnx_single=latency(lambda f:predict(session,f)[1],X[test][:1]),onnx_batch=latency(lambda f:predict(session,f)[1],X[test])),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (output/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))

if __name__=='__main__':main()
