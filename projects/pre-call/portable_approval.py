"""Verify a refit against the separately approved, immutable course artifact."""
import hashlib
import json
import math
from pathlib import Path
from service import predict, trusted_load

# Release trust anchor: changing an approved model requires explicit new approval.
TRUSTED_SHA256 = 'eada3a499be91ec06fdf390cb7f5a9d42dd41ff26e3a1b6c3141844eb31d172f'
PARAMETER_ATOL = 1e-12
PROBABILITY_ATOL = 1e-12
GRID_COUNTS = [None, 0, 1, 3, 6, 9, 20, 21, 30, 1000000]
GRID_CHANNELS = ['phone', 'email', 'unknown']


def verify_candidate(candidate, artifact_path, digest_path):
    artifact_path, digest_path = Path(artifact_path), Path(digest_path)
    if digest_path.read_text(encoding='ascii').strip() != TRUSTED_SHA256:
        raise ValueError('Recorded approval does not match release trust anchor')
    approved = trusted_load(artifact_path, TRUSTED_SHA256)
    before = artifact_path.read_bytes()
    if set(candidate) != set(approved):
        raise ValueError('Candidate parameter/schema keys changed')
    exact = ['schema', 'version', 'categories', 'threshold']
    if any(candidate[key] != approved[key] for key in exact):
        raise ValueError('Candidate schema, category order or policy changed')
    differences = {}
    for key in set(approved) - set(exact):
        left = candidate[key] if key == 'coefficients' else [candidate[key]]
        right = approved[key] if key == 'coefficients' else [approved[key]]
        if not isinstance(left, list) or len(left) != len(right):
            raise ValueError('Candidate numeric shape changed')
        for index, (actual, expected) in enumerate(zip(left, right)):
            if type(actual) not in (int, float) or not math.isfinite(actual):
                raise ValueError('Candidate nonfinite/nonnumeric parameter')
            label = f'{key}[{index}]' if key == 'coefficients' else key
            differences[label] = actual - expected
            if abs(differences[label]) > PARAMETER_ATOL:
                raise ValueError(f'Candidate parameter changed: {label}')
    cases = []
    for count in GRID_COUNTS:
        for channel in GRID_CHANNELS:
            request = dict(schema='pre-call-v1', prior_contacts=count, channel=channel)
            reference, fitted = predict(approved, request), predict(candidate, request)
            difference = fitted['probability_subscribed'] - reference['probability_subscribed']
            if abs(difference) > PROBABILITY_ATOL or fitted['contact'] != reference['contact']:
                raise ValueError('Candidate probability or policy changed on fixed grid')
            cases.append(dict(prior_contacts=count, channel=channel,
                probability_difference=difference, approved_probability=reference['probability_subscribed'],
                candidate_probability=fitted['probability_subscribed'], contact=reference['contact']))
    if artifact_path.read_bytes() != before:
        raise ValueError('Approved bytes changed during verification')
    candidate_payload = json.dumps(candidate, indent=2).encode('utf-8')
    report = dict(status='passed', approved_sha256=TRUSTED_SHA256,
        candidate_sha256=hashlib.sha256(candidate_payload).hexdigest(),
        byte_identical=candidate_payload == before, approved_bytes_preserved=True,
        parameter_absolute_tolerance=PARAMETER_ATOL, probability_absolute_tolerance=PROBABILITY_ATOL,
        parameter_differences=differences,
        maximum_parameter_absolute_difference=max(map(abs, differences.values())),
        maximum_probability_absolute_difference=max(abs(c['probability_difference']) for c in cases),
        policy_rule='exact same decisions on predeclared 30-case grid; exact threshold and category order',
        grid=cases)
    return approved, report
