import unittest
from anomaly_platform import stats
class TestStats(unittest.TestCase):
    def test_mean(self): self.assertEqual(stats.mean([1,2,3]),2)
    def test_mean_empty(self): self.assertRaises(ValueError,stats.mean,[])
    def test_median_odd(self): self.assertEqual(stats.median([3,1,2]),2)
    def test_median_even(self): self.assertEqual(stats.median([1,2,3,4]),2.5)
    def test_stdev_zero(self): self.assertEqual(stats.stdev([5,5,5]),0)
    def test_variance(self): self.assertAlmostEqual(stats.variance([1,2,3]),2/3)
    def test_quantile(self): self.assertEqual(stats.quantile([0,10],0.5),5)
    def test_quantile_bad(self): self.assertRaises(ValueError,stats.quantile,[1],2)
    def test_mad(self): self.assertEqual(stats.mad([1,1,2,2,4]),1)
    def test_iqr(self): self.assertEqual(stats.iqr([1,2,3,4]),1.5)
    def test_ewma(self): self.assertEqual(len(stats.ewma_series([1,2,3],0.5)),3)
    def test_ewma_alpha(self): self.assertRaises(ValueError,stats.ewma_series,[1],0)
    def test_rolling(self): self.assertEqual(stats.rolling_mean([1,2,3],2),[1,1.5,2.5])
    def test_correlation(self): self.assertAlmostEqual(stats.correlation([1,2,3],[2,4,6]),1)
    def test_normalize(self): self.assertEqual(stats.minmax_normalize([0,5,10]),[0,0.5,1])
if __name__=='__main__': unittest.main()
