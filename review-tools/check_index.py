"""Verify retained evidence bytes against an offline index; never attest host origin."""
import argparse
import json
from strict_json import loads
from pathlib import Path
from index_report import index


def check(index_path, report_path, capture_path):
    recorded = loads(Path(index_path).read_text())
    if not isinstance(recorded, dict):
        raise ValueError('Index must be an object')
    for key in ('project_url', 'observed_at'):
        if not isinstance(recorded.get(key), str):
            raise ValueError(f'Missing or invalid {key}')
    expected = index(report_path, capture_path, recorded['project_url'], recorded['observed_at'])
    # Compare canonical JSON so booleans cannot masquerade as integers.
    if json.dumps(recorded, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('Index does not match retained evidence or supported unverified claims')
    return {'integrity': 'pass', 'host_execution_proven': False,
            'scope': 'Retained bytes and index consistency only; provenance independently required.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('index'); parser.add_argument('report'); parser.add_argument('capture')
    args = parser.parse_args()
    try:
        result = check(args.index, args.report, args.capture)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f'{exc}\n')
    print(json.dumps(result))
