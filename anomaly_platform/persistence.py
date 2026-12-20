import json, csv, pathlib
class JsonStore:
    def __init__(self, path): self.path=pathlib.Path(path)
    def save(self, data):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.path.write_text(json.dumps(data,indent=2,sort_keys=True),encoding="utf-8")
        return str(self.path)
    def load(self):
        if not self.path.exists(): raise FileNotFoundError(str(self.path))
        return json.loads(self.path.read_text(encoding="utf-8"))
    def append_run(self, run):
        data=[]
        if self.path.exists():
            try: data=self.load()
            except Exception: data=[]
            if not isinstance(data,list): data=[data]
        data.append(run); self.save(data); return len(data)
def save_csv(anomalies, path):
    p=pathlib.Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("w",newline="",encoding="utf-8") as f:
        wr=csv.writer(f); wr.writerow(["index","value","score","detector","severity"])
        for a in anomalies:
            d=a.to_dict() if hasattr(a,"to_dict") else a
            wr.writerow([d["index"],d["value"],d["score"],d["detector"],d["severity"]])
    return str(p)
