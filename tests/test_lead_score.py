import csv
import tempfile
import unittest
from pathlib import Path
from lead_score import score, run


class ScoringTests(unittest.TestCase):
    def test_full_match(self):
        self.assertEqual(score(dict(company='A', industry='SaaS', employees='45', region='Nigeria', signal='hiring'))[:2], (100, 'high'))

    def test_missing_size(self):
        self.assertEqual(score(dict(company='A', industry='retail', employees='', region='Canada', signal='none'))[:2], (0, 'low'))

    def test_medium_boundary(self):
        self.assertEqual(score(dict(company='A', industry='software', employees='201', region='Ghana', signal='none'))[:2], (50, 'medium'))

    def test_csv_pipeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'out.csv'
            self.assertEqual(run('examples/companies.csv', dest), 5)
            with dest.open(newline='') as f:
                rows = list(csv.DictReader(f))
            self.assertEqual([int(r['score']) for r in rows], [100, 70, 60, 50, 0])

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'bad.csv'
            source.write_text('company\nA\n')
            with self.assertRaises(ValueError):
                run(source, Path(tmp) / 'out.csv')


if __name__ == '__main__':
    unittest.main()
