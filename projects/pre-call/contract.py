"""Appendix D.2 synthetic pre-call input generator and deterministic contract."""
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = 'pre-call-v1'
FIELDS = ['call_id', 'customer_id', 'prediction_time_utc', 'prior_contacts', 'channel', 'subscribed_within_7d', 'label_available_at_utc', 'call_duration_seconds']

def stamp(day):
    return (datetime(2025, 1, 1, tzinfo=timezone.utc) + timedelta(days=day)).isoformat()

def generate():
    rows = []
    for cohort, start in enumerate([0, 35, 70, 105]):
        for customer in range(48):
            for call in range(2):
                day = start + customer % 10 + 7 * call
                positive = int((customer * 7 + call * 11 + cohort * 3) % 17 < 5)
                rows.append(dict(zip(FIELDS, [f'call-{cohort}-{customer:02}-{call}', f'customer-{cohort}-{customer:02}', stamp(day), '' if customer % 13 == 0 else str(customer % 6), ['phone', 'email'][customer % 2], str(positive), stamp(day + 10), str(20 + 100 * positive)])))
    rows += [dict(rows[0]), dict(rows[97])]
    rows += [dict(rows[0], call_id='malformed-1', prediction_time_utc='yesterday'), dict(rows[0], call_id='malformed-2', prior_contacts='-3')]
    return rows

def clean(rows):
    accepted, audit, rejected, seen = [], [], [], {}
    for number, row in enumerate(rows, start=2):
        reason = None
        try:
            if set(row) != set(FIELDS) or not row['call_id'].strip() or not row['customer_id'].strip():
                raise ValueError('invalid_identifiers_or_schema')
            prediction = datetime.fromisoformat(row['prediction_time_utc'])
            available = datetime.fromisoformat(row['label_available_at_utc'])
            if prediction.utcoffset() != timedelta(0) or available.utcoffset() != timedelta(0):
                raise ValueError('timestamp_requires_utc')
            if available != prediction + timedelta(days=10):
                raise ValueError('invalid_label_delay')
            contacts = None if row['prior_contacts'] == '' else int(row['prior_contacts'])
            if contacts is not None and contacts < 0:
                raise ValueError('negative_prior_contacts')
            if row['channel'] not in ['phone', 'email'] or row['subscribed_within_7d'] not in ['0', '1']:
                raise ValueError('invalid_category_or_label')
            duration = int(row['call_duration_seconds'])
            if duration < 0:
                raise ValueError('negative_duration')
        except (ValueError, KeyError) as error:
            reason = str(error)
        status = 'accepted'
        if reason:
            status = 'quarantine'
            rejected.append(dict(row, reason=reason))
        elif row['call_id'] in seen:
            status = 'duplicate' if seen[row['call_id']] == row else 'quarantine'
            reason = 'exact_replay' if status == 'duplicate' else 'conflicting_call_id'
            if status == 'quarantine':
                rejected.append(dict(row, reason=reason))
        else:
            seen[row['call_id']] = dict(row)
            typed = dict(row, prior_contacts=contacts, subscribed_within_7d=int(row['subscribed_within_7d']))
            # The post-call field never enters the clean feature table.
            del typed['call_duration_seconds']
            accepted.append(typed)
        audit.append({'raw_line': number, 'call_id': row.get('call_id'), 'status': status, 'reason': reason})
    return accepted, audit, rejected

def main():
    output = ROOT / 'data'
    output.mkdir(exist_ok=True)
    path = output / 'raw.csv'
    rows = generate()
    buffer = __import__('io').StringIO(newline='')
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    payload = buffer.getvalue().encode('utf-8')
    if path.exists():
        assert path.read_bytes() == payload, 'raw input changed; preserve it and investigate'
    else:
        path.write_bytes(payload)
    with path.open(newline='', encoding='utf-8') as stream:
        raw = list(csv.DictReader(stream))
    accepted, audit, rejected = clean(raw)
    assert len(raw) == 388 and len(accepted) == 384 and len(rejected) == 2
    assert sum(a['status'] == 'duplicate' for a in audit) == 2
    cohorts = [[row for row in accepted if row['customer_id'].startswith(f'customer-{index}-')] for index in range(4)]
    for index, cohort in enumerate(cohorts):
        assert len(cohort) == 96
        assert len({r['customer_id'] for r in cohort}) == 48
        assert {r['subscribed_within_7d'] for r in cohort} == {0, 1}
        assert all('call_duration_seconds' not in row for row in cohort)
        for later in cohorts[index+1:]:
            assert {r['customer_id'] for r in cohort}.isdisjoint(r['customer_id'] for r in later)
            assert {r['call_id'] for r in cohort}.isdisjoint(r['call_id'] for r in later)
            assert max(r['prediction_time_utc'] for r in cohort) < min(r['prediction_time_utc'] for r in later)
            assert max(r['label_available_at_utc'] for r in cohort) < min(r['prediction_time_utc'] for r in later)
    for name, value in [('clean', accepted), ('audit', audit), ('rejects', rejected)]:
        (output / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')
    report = {'status': 'passed', 'generator': VERSION, 'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'raw_sha256': hashlib.sha256(payload).hexdigest(), 'raw': len(raw), 'accepted': len(accepted), 'duplicate': 2, 'quarantined': len(rejected), 'cohort_counts': [len(c) for c in cohorts], 'cohort_roles': ['training', 'calibration', 'policy', 'final_test'], 'positive_counts': [sum(r['subscribed_within_7d'] for r in c) for c in cohorts], 'checks': ['group_disjoint', 'call_disjoint', 'strict_time_order', 'labels_mature_before_next_cohort', 'both_classes', 'forbidden_field_absent']}
    (output / 'contract-report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
