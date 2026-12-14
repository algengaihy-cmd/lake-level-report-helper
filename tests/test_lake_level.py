import unittest
from lake_level import summarize, missing_days, format_report
R=[('2026-12-01',12.40),('2026-12-02',12.42),('2026-12-04',12.41)]
class T(unittest.TestCase):
 def test_change(self): self.assertEqual(summarize(R)['change_m'],0.01)
 def test_missing(self): self.assertEqual(missing_days(R),['2026-12-03'])
 def test_report(self): self.assertIn('12.40',format_report(R))
if __name__=='__main__': unittest.main()
