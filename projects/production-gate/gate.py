"""CPU classical pipeline and artifact recovery pilot."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import time
import numpy as np
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
SCHEMA = 'items-v1'

def predict(artifact, request):
    if artifact.get('schema') != SCHEMA:
        raise ValueError('artifact schema must be items-v1; reload approved artifact')
    if set(request) != {'schema', 'item_count'} or request['schema'] != SCHEMA:
        raise ValueError('request needs schema items-v1 and item_count only')
    count = request['item_count']
    if count is not None and (type(count) not in (int, float) or not math.isfinite(count) or count < 0):
        raise ValueError('item_count must be a finite nonnegative number or null')
    value = artifact['median'] if count is None else count
    scaled = (value - artifact['mean']) / artifact['scale']
    logit = artifact['coefficient'] * scaled + artifact['intercept']
    probability = 1 / (1 + math.exp(-logit)) if logit >= 0 else math.exp(logit) / (1 + math.exp(logit))
    return {'probability_late': probability, 'review': probability >= artifact['threshold'], 'version': artifact['version']}

def trusted_load(path, expected_hash):
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != expected_hash:
        raise ValueError('artifact digest mismatch; restore approved bytes')
    artifact = json.loads(payload)
    predict(artifact, {'schema': SCHEMA, 'item_count': 1})
    return artifact

def demo():
    output = ROOT / 'evidence'
    output.mkdir(exist_ok=True)
    x = np.array([[1.], [2.], [3.], [4.], [5.], [6.], [np.nan]])
    y = [0, 0, 0, 1, 1, 1, 0]
    pipeline = make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), LogisticRegression(C=1., solver='lbfgs', max_iter=1000))
    pipeline.fit(x, y)
    imputer, scaler, model = [step[1] for step in pipeline.steps]
    artifact = {'schema': SCHEMA, 'version': 'pilot-1', 'median': float(imputer.statistics_[0]), 'mean': float(scaler.mean_[0]), 'scale': float(scaler.scale_[0]), 'coefficient': float(model.coef_[0, 0]), 'intercept': float(model.intercept_[0]), 'threshold': .5}
    payload = json.dumps(artifact, indent=2).encode('utf-8')
    path = output / 'approved-model.json'
    path.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    loaded = trusted_load(path, digest)
    checks = {}
    for value in [None, 0, 3, 5, 1000000]:
        result = predict(loaded, {'schema': SCHEMA, 'item_count': value})
        original = pipeline.predict_proba([[np.nan if value is None else value]])[0, 1]
        assert abs(result['probability_late'] - original) < 1e-12
    checks['train_serve_reload_parity'] = 'passed'
    errors = []
    for request in [{'schema': SCHEMA, 'item_count': -1}, {'schema': SCHEMA, 'item_count': True}, {'schema': SCHEMA, 'item_count': float('nan')}, {'schema': 'items-v2', 'item_count': 3}]:
        try:
            predict(loaded, request)
        except ValueError as error:
            errors.append(str(error))
        else:
            raise AssertionError('invalid request accepted')
    checks['invalid_input'] = 'passed'
    try:
        predict(dict(loaded, schema='items-v99'), {'schema': SCHEMA, 'item_count': 3})
    except ValueError as error:
        errors.append(str(error))
    else:
        raise AssertionError('incompatible artifact accepted')
    recovered = trusted_load(path, digest)
    assert predict(recovered, {'schema': SCHEMA, 'item_count': 5}) == predict(loaded, {'schema': SCHEMA, 'item_count': 5})
    checks['artifact_mismatch_recovery'] = 'passed'
    try:
        trusted_load(path, '0' * 64)
    except ValueError as error:
        errors.append(str(error))
    else:
        raise AssertionError('unapproved artifact accepted')
    checks['digest_rejection'] = 'passed'
    start = time.perf_counter()
    for _ in range(1000):
        predict(loaded, {'schema': SCHEMA, 'item_count': 5})
    elapsed = time.perf_counter() - start
    report = {'status': 'passed', 'scope': 'ML_PROMPT D.1 small production technical gate', 'environment': {'python': platform.python_version(), 'sklearn': sklearn.__version__, 'numpy': np.__version__}, 'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'artifact_sha256': digest, 'checks': checks, 'observed_errors': errors, 'predictions': {str(v): predict(loaded, {'schema': SCHEMA, 'item_count': v}) for v in [2, 5]}, 'load_check': {'requests': 1000, 'elapsed_seconds': elapsed, 'transport': 'in-process'}}
    (output / 'run.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--item-count', type=float)
    args = parser.parse_args()
    if args.item_count is None:
        demo()
    else:
        report = json.loads((ROOT / 'evidence/run.json').read_text())
        approved = trusted_load(ROOT / 'evidence/approved-model.json', report['artifact_sha256'])
        print(json.dumps(predict(approved, {'schema': SCHEMA, 'item_count': args.item_count})))
