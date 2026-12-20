import unittest, tempfile, pathlib, json
from anomaly_platform.api import AnomalyAPI
from anomaly_platform.streaming import StreamingDetector
from anomaly_platform.multivariate import DiagonalMahalanobis, CorrelationMonitor
from anomaly_platform.timeseries import decompose, seasonal_indices, trend_slope, seasonal_residual_detect
from anomaly_platform.alerts import AlertManager
from anomaly_platform.persistence import JsonStore, save_csv
from anomaly_platform.reporting import markdown_report, html_report, csv_report, summary_stats
from anomaly_platform.synthetic import generate_series, generate_multivariate
from anomaly_platform.scoring import evaluate, severity_from_score
from anomaly_platform.validation import validate_series, parse_values, validate_rows
from anomaly_platform.pipeline import Pipeline
from anomaly_platform.cli import main
BASE=[10,11,10,12,11,10,11,12,10,11,10,11,95]
class TestPlatform(unittest.TestCase):
    def setUp(self): self.api=AnomalyAPI()
    def test_health(self): self.assertEqual(self.api.health()["status"],"ok")
    def test_list(self): self.assertIn("mad",self.api.list_detectors())
    def test_detect(self): self.assertTrue(self.api.detect(BASE,"mad")["anomalies"])
    def test_detect_ensemble(self): self.assertTrue(self.api.detect_ensemble(BASE)["anomalies"])
    def test_multivariate(self):
        rows,_=generate_multivariate(40,seed=2); self.assertIn("correlations",self.api.detect_multivariate(rows))
    def test_evaluate_api(self): self.assertIn("f1",self.api.evaluate(BASE,[12],"mad"))
    def test_pipeline(self): self.assertIn("report_markdown",Pipeline("mad").run(BASE))
    def test_streaming(self):
        d=StreamingDetector(window=20,threshold=3); out=d.update_many([10,11]*10+[100]); self.assertTrue(out)
    def test_streaming_reset(self):
        d=StreamingDetector(); d.update_many([1,2,3]); d.reset(); self.assertEqual(d.state()["count"],0)
    def test_streaming_bad(self): self.assertRaises(ValueError,StreamingDetector().update,"x")
    def test_mahalanobis(self):
        rows=[[0,0],[0.1,0.1],[-0.1,0],[0,0.1],[9,9]]*2; self.assertTrue(DiagonalMahalanobis(2).detect(rows))
    def test_correlation_pairs(self): self.assertTrue(CorrelationMonitor().pairs([[1,2],[2,4],[3,6],[4,8]])[0]["strong"])
    def test_decompose(self):
        vals=[10+(i%7) for i in range(35)]; self.assertEqual(len(decompose(vals,7)["residual"]),35)
    def test_seasonal_idx(self): self.assertEqual(len(seasonal_indices([1,2]*10,2)),2)
    def test_trend(self): self.assertAlmostEqual(trend_slope([1,2,3,4]),1)
    def test_seasonal_detect(self): self.assertIsInstance(seasonal_residual_detect([10+(i%7) for i in range(35)]+[100],7),list)
    def test_alerts(self):
        from anomaly_platform.detectors import MADDetector
        mgr=AlertManager(cooldown=0); self.assertTrue(mgr.process(MADDetector().detect(BASE)))
    def test_alert_summary(self): self.assertEqual(AlertManager().summary()["total"],0)
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as td:
            s=JsonStore(pathlib.Path(td)/"x.json"); s.save({"a":1}); self.assertEqual(s.load()["a"],1)
    def test_append_run(self):
        with tempfile.TemporaryDirectory() as td:
            s=JsonStore(pathlib.Path(td)/"x.json"); s.append_run({"a":1}); self.assertEqual(s.append_run({"b":2}),2)
    def test_csv_save(self):
        from anomaly_platform.detectors import MADDetector
        with tempfile.TemporaryDirectory() as td:
            p=save_csv(MADDetector().detect(BASE),pathlib.Path(td)/"a.csv"); self.assertTrue(pathlib.Path(p).exists())
    def test_reports(self):
        from anomaly_platform.detectors import MADDetector
        a=MADDetector().detect(BASE)
        self.assertIn("#",markdown_report(BASE,a)); self.assertIn("<html",html_report(BASE,a)); self.assertIn("index",csv_report(a))
    def test_summary(self): self.assertEqual(summary_stats(BASE,[])["count"],len(BASE))
    def test_synthetic(self):
        v,idx=generate_series(50,seed=3,anomaly_count=3); self.assertEqual((len(v),len(idx)),(50,3))
    def test_synthetic_mv(self):
        rows,idx=generate_multivariate(30); self.assertEqual(len(rows[0]),3)
    def test_evaluate(self):
        r=evaluate([1,2],[2,3]); self.assertEqual(r["tp"],1); self.assertAlmostEqual(r["precision"],0.5)
    def test_severity(self): self.assertEqual(severity_from_score(10,3),"critical")
    def test_validate(self): self.assertRaises(ValueError,validate_series,[1,2])
    def test_validate_nan(self): self.assertRaises(ValueError,validate_series,[1,2,float("nan")])
    def test_parse(self): self.assertEqual(parse_values("1,2,3"),[1.0,2.0,3.0])
    def test_parse_bad(self): self.assertRaises(ValueError,parse_values,"a,b")
    def test_rows_ragged(self): self.assertRaises(ValueError,validate_rows,[[1,2],[3],[4,5]])
    def test_cli_detectors(self): self.assertEqual(main(["detectors"]),0)
    def test_cli_detect(self): self.assertEqual(main(["detect","--values","10,11,10,12,95,11","--detector","mad"]),0)
    def test_cli_bad(self): self.assertEqual(main(["detect","--values","x"]),2)
    def test_cli_demo(self): self.assertEqual(main(["demo"]),0)
if __name__=='__main__': unittest.main()
