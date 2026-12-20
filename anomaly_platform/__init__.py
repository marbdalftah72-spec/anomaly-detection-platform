"""Anomaly Detection Platform (stdlib only)."""
from .api import AnomalyAPI
from .detectors import ZScoreDetector, MADDetector, IQRDetector, EnsembleDetector
from .models import Anomaly, Series
__version__="1.0.0"
__all__=["AnomalyAPI","ZScoreDetector","MADDetector","IQRDetector","EnsembleDetector","Anomaly","Series","__version__"]
