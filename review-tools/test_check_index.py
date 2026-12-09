import json
from pathlib import Path
import tempfile
import unittest
from check_index import check
from index_report import index

ROOT = Path(__file__).resolve().parents[1]
class CheckIndexTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.report = self.root / 'report.json'
        self.report.write_bytes((ROOT / 'review-result.json').read_bytes())
        self.capture = self.root / 'capture.txt'
        self.capture.write_text('Synthetic fixture, NOT host evidence')
        self.path = self.root / 'index.json'
        self.record = index(self.report, self.capture, 'https://replit.com/@fixture/project', '2026-12-06T09:00:00+02:00')
        self.save()
    def save(self): self.path.write_text(json.dumps(self.record))
    def test_consistency_is_not_host_acceptance(self):
        self.assertFalse(check(self.path, self.report, self.capture)['host_execution_proven'])
    def test_capture_replacement_rejected(self):
        self.capture.write_text('Replaced capture')
        with self.assertRaises(ValueError): check(self.path, self.report, self.capture)
    def test_report_reformat_changes_retained_bytes(self):
        self.report.write_text(json.dumps(json.loads(self.report.read_text())))
        with self.assertRaises(ValueError): check(self.path, self.report, self.capture)
    def test_fabricated_claims_rejected(self):
        for key, value in [('host_execution_proven', True), ('approval', 'approved'), ('public_listing', 'live'), ('submission_receipt', 'receipt'), ('agent_discovery', 'verified'), ('index_version', '9.0.0'), ('extra', 'claim')]:
            with self.subTest(key=key):
                original = dict(self.record)
                self.record[key] = value; self.save()
                with self.assertRaises(ValueError): check(self.path, self.report, self.capture)
                self.record = original
    def test_malformed_indexes_rejected(self):
        for value in [[], None, {}, {'project_url': 1, 'observed_at': False}]:
            self.path.write_text(json.dumps(value))
            with self.subTest(value=value), self.assertRaises(ValueError): check(self.path, self.report, self.capture)
    def test_missing_capture_rejected(self):
        self.capture.unlink()
        with self.assertRaises(OSError): check(self.path, self.report, self.capture)
    def test_conflicting_top_level_index_claim_rejected(self):
        # Last-key-wins parsing previously hid the first host-origin claim.
        self.path.write_text('{"host_execution_proven":true,' + json.dumps(self.record)[1:])
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON'):
            check(self.path, self.report, self.capture)
    def test_nested_duplicate_report_field_rejected(self):
        data = self.report.read_text()
        data = data.replace('"sha256": {', '"sha256": {"preview.mjs":"forged",', 1)
        self.assertNotEqual(data, self.report.read_text())
        self.report.write_text(data)
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON'):
            index(self.report, self.capture, self.record['project_url'], self.record['observed_at'])
    def test_non_json_constants_rejected_before_integrity(self):
        for constant in ['NaN', 'Infinity', '-Infinity']:
            with self.subTest(constant=constant):
                self.path.write_text('{"extra":' + constant + '}')
                with self.assertRaisesRegex(ValueError, 'Non-JSON numeric'):
                    check(self.path, self.report, self.capture)
                self.report.write_text('{"extra":' + constant + '}')
                with self.assertRaisesRegex(ValueError, 'Non-JSON numeric'):
                    index(self.report, self.capture, self.record['project_url'], self.record['observed_at'])
if __name__ == '__main__': unittest.main()
