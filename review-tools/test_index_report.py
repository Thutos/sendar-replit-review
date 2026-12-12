import json
from pathlib import Path
import tempfile
import unittest
from index_report import index
ROOT = Path(__file__).resolve().parents[1]
URL = 'https://replit.com/@Thutos/Sendar-Integration-Review-Mock-Only'
DATE = '2026-12-03T09:00:00+02:00'
class IndexTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.capture = Path(self.folder.name) / 'synthetic-capture.txt'
        self.capture.write_text('Synthetic fixture, not host evidence')
        self.report = Path(self.folder.name) / 'report.json'
        self.report.write_bytes((ROOT / 'review-result.json').read_bytes())
    def run_index(self, url=URL, date=DATE):
        return index(self.report, self.capture, url, date)
    def test_local_report_never_attests_host(self):
        result = self.run_index()
        self.assertEqual(result['report_integrity'], 'pass')
        self.assertFalse(result['host_execution_proven'])
        self.assertIsNone(result['approval'])
        self.assertEqual(result['agent_discovery'], 'not_verified')
    def test_wrong_origin_and_ambiguous_urls_rejected(self):
        for url in ('http://replit.com/@x/y', 'https://replit.com.evil/@x/y',
                    URL+'?token=secret', URL+'#fragment', 'https://replit.com/@x/', URL+'/extra'):
            with self.subTest(url=url), self.assertRaises(ValueError): self.run_index(url=url)
    def test_empty_owner_controls_and_aliases_rejected(self):
        for url in ('https://replit.com/@/project',
                    'https://replit.com/@owner/.', 'https://replit.com/@owner/..',
                    'https://replit.com/@owner/%2e%2e',
                    'https://replit.com/@owner/project%2fother',
                    'https://replit.com/@owner/project name',
                    ' ' + URL, URL + '\n', URL.replace('@Thutos', '@Thu\ttos'),
                    URL.replace('Review', 'Re\nview')):
            with self.subTest(url=repr(url)), self.assertRaises(ValueError):
                self.run_index(url=url)
    def test_canonical_context_preserved_exactly(self):
        url = 'https://replit.com/@Owner_1/project-1.2_test~mock'
        self.assertEqual(self.run_index(url=url)['project_url'], url)
    def test_timezone_required(self):
        with self.assertRaises(ValueError): self.run_index(date='2026-12-03T09:00:00')
    def test_altered_report_rejected(self):
        report = json.loads(self.report.read_text())
        report['sha256']['preview.mjs'] = '0' * 64
        self.report.write_text(json.dumps(report))
        with self.assertRaises(ValueError): self.run_index()
    def test_empty_capture_rejected(self):
        self.capture.write_bytes(b'')
        with self.assertRaises(ValueError): self.run_index()
    def test_cli_does_not_overwrite_existing_evidence(self):
        import subprocess, sys
        output = Path(self.folder.name) / 'index.json'
        output.write_text('preserve')
        run = subprocess.run([sys.executable, '-B', str(ROOT/'review-tools/index_report.py'),
             str(self.report), str(self.capture), '--project-url', URL, '--observed-at', DATE,
             '--output', str(output)], capture_output=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(output.read_text(), 'preserve')
if __name__ == '__main__': unittest.main()
