import unittest
from anomaly_platform.detectors import *
BASE=[10,11,10,12,11,10,11,12,10,11,10,11]
class TestDetectors(unittest.TestCase):
    def test_zscore_finds(self): self.assertTrue(any(a.index==12 for a in ZScoreDetector(2).detect(BASE+[95])))
    def test_zscore_clean(self): self.assertEqual(ZScoreDetector(3).detect(BASE),[])
    def test_mad_finds(self): self.assertTrue(MADDetector().detect(BASE+[95]))
    def test_iqr_finds(self): self.assertTrue(IQRDetector().detect(BASE+[95]))
    def test_ewma_runs(self): self.assertEqual(len(EWMADetector().scores(BASE)),len(BASE))
    def test_rolling_causal(self):
        s=RollingZScoreDetector(3,5).scores(BASE+[95]); self.assertGreater(s[-1],3)
    def test_constant(self): self.assertEqual(ZScoreDetector().detect([7]*10),[])
    def test_scores_len(self): self.assertEqual(len(MADDetector().scores(BASE)),len(BASE))
    def test_unknown(self): self.assertRaises(ValueError,get_detector,"nope")
    def test_get(self): self.assertEqual(get_detector("mad").name,"mad")
    def test_bad_threshold(self): self.assertRaises(ValueError,ZScoreDetector,0)
    def test_ensemble(self): self.assertTrue(EnsembleDetector(min_votes=2).detect(BASE+[95]))
    def test_ensemble_votes(self): self.assertRaises(ValueError,EnsembleDetector,min_votes=99)
    def test_anomaly_dict(self):
        a=ZScoreDetector(1).detect(BASE+[95])[0].to_dict(); self.assertIn("severity",a)
if __name__=='__main__': unittest.main()
