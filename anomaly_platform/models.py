from dataclasses import dataclass, field, asdict
@dataclass
class Anomaly:
    index:int; value:float; score:float; detector:str; severity:str="medium"; label:str=""
    def to_dict(self): return asdict(self)
    @classmethod
    def from_dict(cls,d): return cls(**d)
@dataclass
class Series:
    name:str; values:list; timestamps:list=field(default_factory=list)
    def __len__(self): return len(self.values)
    def to_dict(self): return asdict(self)
@dataclass
class DetectorConfig:
    detector:str="zscore"; threshold:float=3.0; window:int=20; alpha:float=0.3
    def to_dict(self): return asdict(self)
@dataclass
class Alert:
    index:int; severity:str; message:str; score:float=0.0
    def to_dict(self): return asdict(self)
