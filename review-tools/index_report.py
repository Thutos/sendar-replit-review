"""Index a downloaded report and capture; never attest host provenance. No network."""
import argparse
import hashlib
import json
import re
from strict_json import loads
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
from verify_report import verify

PIN = 'c36d26903e58d308209b57565edefd916f7dfdabd277288ea60a1e5d6aa31275'

def index(report_path, capture_path, project_url, observed_at):
    # Validate the original string: urlsplit silently discards ASCII controls.
    # Retain only an unambiguous, canonical project reference, not URL aliases.
    if not isinstance(project_url, str) or not re.fullmatch(
            r'https://replit[.]com/@[A-Za-z0-9_-]+/[A-Za-z0-9_.~-]+', project_url):
        raise ValueError('Expected canonical https://replit.com/@owner/project without escapes or controls')
    url = urlsplit(project_url)
    if url.path.rsplit('/', 1)[-1] in ('.', '..'):
        raise ValueError('Project name cannot be a dot path segment')
    if datetime.fromisoformat(observed_at.replace('Z', '+00:00')).tzinfo is None:
        raise ValueError('Observation timestamp requires timezone')
    archive = Path(__file__).with_name('sendar-replit-review-0.1.7.zip')
    if hashlib.sha256(archive.read_bytes()).hexdigest() != PIN:
        raise ValueError('Not the pinned 0.1.7 archive')
    report_bytes = Path(report_path).read_bytes()
    result = verify(archive, loads(report_bytes))
    if result['integrity'] != 'pass':
        raise ValueError('Report integrity failed')
    capture = Path(capture_path).read_bytes()
    if not capture:
        raise ValueError('Empty capture')
    return dict(index_version='0.1.0', package_version='0.1.7', archive_sha256=PIN,
                project_url=project_url, observed_at=observed_at,
                report_sha256=hashlib.sha256(report_bytes).hexdigest(),
                capture_sha256=hashlib.sha256(capture).hexdigest(),
                report_integrity='pass', host_execution_proven=False,
                provenance='User-supplied URL, timestamp and capture; independently review capture contents and origin.',
                agent_discovery='not_verified', submission_receipt=None, approval=None, public_listing=None)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('report'); p.add_argument('capture')
    p.add_argument('--project-url', required=True); p.add_argument('--observed-at', required=True)
    p.add_argument('--output', required=True)
    args = p.parse_args()
    try:
        result = index(args.report, args.capture, args.project_url, args.observed_at)
        with Path(args.output).open('x') as output:
            output.write(json.dumps(result, indent=2) + '\n')
    except (OSError, ValueError) as exc:
        p.exit(1, f'{exc}\n')
    print('Index saved; host provenance and approvals remain unverified.')
