import argparse, json, sys
from .api import AnomalyAPI
from .synthetic import generate_series
from .validation import parse_values
from .reporting import markdown_report, csv_report
from .detectors import get_detector, EnsembleDetector
def build_parser():
    p=argparse.ArgumentParser(prog="anomaly-platform",description="Anomaly Detection Platform")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("demo"); sub.add_parser("detectors")
    d=sub.add_parser("detect"); d.add_argument("--values",required=True)
    d.add_argument("--detector",default="zscore"); d.add_argument("--threshold",type=float)
    d.add_argument("--format",choices=["json","markdown","csv"],default="json")
    return p
def main(argv=None):
    args=build_parser().parse_args(argv); api=AnomalyAPI()
    try:
        if args.cmd=="detectors": print(json.dumps(api.list_detectors())); return 0
        if args.cmd=="demo":
            values,truth=generate_series(80,seed=1,anomaly_count=4)
            result=api.detect(values,detector="mad")
            print(json.dumps({"injected":truth,"result":result},indent=2)); return 0
        vals=parse_values(args.values)
        if args.format=="json":
            print(json.dumps(api.detect(vals,args.detector,args.threshold),indent=2))
        else:
            det=EnsembleDetector() if args.detector=="ensemble" else get_detector(args.detector,args.threshold)
            anomalies=det.detect(vals)
            print(markdown_report(vals,anomalies) if args.format=="markdown" else csv_report(anomalies),end="")
        return 0
    except (ValueError,FileNotFoundError) as e:
        print(f"error: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
