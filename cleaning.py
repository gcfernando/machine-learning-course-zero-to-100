"""Deterministic order validation and training-only missing-count replacement."""
import argparse
import csv
import json
import re
from pathlib import Path
from statistics import median


def read_rows(path):
    with open(path, newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['order_id', 'service', 'items']:
            raise ValueError('Required header is order_id,service,items')
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError('Every row must have exactly three fields')
    return rows


def inspect(rows):
    variants = {}
    for row in rows:
        variants.setdefault(row['order_id'], set()).add(tuple(row.values()))
    seen = set()
    accepted, audit = [], []
    for row in rows:
        key = tuple(row.values())
        reason = None
        if not row['order_id'].strip():
            reason = 'missing_id'
        elif len(variants[row['order_id']]) > 1:
            reason = 'conflicting_id'
        elif key in seen:
            reason = 'duplicate'
        seen.add(key)
        raw = row['items'].strip()
        if reason is None and raw and not re.fullmatch(r'[0-9]+', raw):
            reason = 'negative_count' if re.fullmatch(r'-[0-9]+', raw) else 'invalid_count'
        if reason:
            audit.append(dict(row, reason=reason))
        else:
            accepted.append(row)
    return accepted, audit


def fit(rows):
    accepted, _ = inspect(rows)
    counts = [int(row['items']) for row in accepted if row['items'].strip()]
    if not counts:
        raise ValueError('Training needs at least one valid recorded count')
    replacement = median(counts)
    if replacement != int(replacement):
        raise ValueError('Fractional median requires an approved output-type rule')
    return {'version': 1, 'replacement': int(replacement), 'review_above': 20,
            'aliases': {'std': 'standard'}, 'known_services': ['standard', 'express']}


def apply(rows, contract):
    if contract['version'] != 1:
        raise ValueError('Unsupported cleaning contract version')
    accepted, audit = inspect(rows)
    clean = []
    for row in accepted:
        service = row['service'].strip().lower()
        service = contract['aliases'].get(service, service)
        category = service if service in contract['known_services'] else 'unknown'
        if not service:
            category = 'missing'
        filled = not row['items'].strip()
        count = contract['replacement'] if filled else int(row['items'])
        clean.append({'order_id': row['order_id'], 'service': category, 'items': count,
                      'filled': filled, 'high': count > contract['review_above']})
        if category in ['unknown', 'missing']:
            audit.append(dict(row, reason='service_' + category))
    return clean, audit


def write_csv(path, rows, fields):
    with open(path, 'w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=['fit', 'apply'])
    parser.add_argument('input')
    parser.add_argument('--contract', default='outputs/cleaning-contract.json')
    parser.add_argument('--output', default='outputs/orders')
    args = parser.parse_args()
    try:
        rows = read_rows(args.input)
        contract_path = Path(args.contract).resolve()
        if args.operation == 'fit':
            contract = fit(rows)
            contract_path.parent.mkdir(parents=True, exist_ok=True)
            contract_path.write_text(json.dumps(contract, indent=2) + '\n', encoding='utf-8')
        else:
            contract = json.loads(contract_path.read_text(encoding='utf-8'))
        clean, audit = apply(rows, contract)
        output = Path(args.output).resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        write_csv(str(output) + '-clean.csv', clean, ['order_id','service','items','filled','high'])
        write_csv(str(output) + '-review.csv', audit, ['order_id','service','items','reason'])
        rejected = sum(row['reason'] != 'duplicate' and not row['reason'].startswith('service_') for row in audit)
        duplicates = sum(row['reason'] == 'duplicate' for row in audit)
        print(f'raw={len(rows)} clean={len(clean)} duplicate={duplicates} quarantined={rejected} replacement={contract["replacement"]}')
    except (ValueError, KeyError, OSError) as error:
        parser.exit(2, f'Cleaning stopped. {error}\n')


if __name__ == '__main__':
    main()

