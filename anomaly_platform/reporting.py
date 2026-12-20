import html, io, csv
from .stats import mean, stdev
def summary_stats(values, anomalies):
    vals=list(values)
    return {"count":len(vals),"mean":mean(vals),"stdev":stdev(vals),"min":min(vals),"max":max(vals),
            "anomaly_count":len(anomalies),"anomaly_rate":len(anomalies)/len(vals) if vals else 0}
def markdown_report(values, anomalies, title="Anomaly Report"):
    s=summary_stats(values,anomalies)
    lines=[f"# {title}","",f"- Points: {s['count']}",f"- Mean: {s['mean']:.4f}",
           f"- Std dev: {s['stdev']:.4f}",f"- Anomalies: {s['anomaly_count']} ({s['anomaly_rate']:.1%})","",
           "| index | value | score | detector | severity |","|---|---|---|---|---|"]
    for a in anomalies: lines.append(f"| {a.index} | {a.value} | {a.score:.3f} | {a.detector} | {a.severity} |")
    return "\n".join(lines)+"\n"
def html_report(values, anomalies, title="Anomaly Report"):
    rows="".join(f"<tr><td>{a.index}</td><td>{a.value}</td><td>{a.score:.3f}</td><td>{html.escape(a.detector)}</td><td>{a.severity}</td></tr>" for a in anomalies)
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title></head><body><h1>{html.escape(title)}</h1><table>{rows}</table></body></html>"
def csv_report(anomalies):
    buf=io.StringIO(); wr=csv.writer(buf); wr.writerow(["index","value","score","detector","severity"])
    for a in anomalies: wr.writerow([a.index,a.value,a.score,a.detector,a.severity])
    return buf.getvalue()
