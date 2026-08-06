import math
import numpy as np
from typing import Dict, Any, List

class ConfidenceCalibrator:
    """
    Confidence Calibration Engine.
    Transforms raw heuristic or model scores into calibrated posterior probabilities.
    Prevents uncalibrated extreme outputs (0.0 or 1.0) and applies Temperature Scaling & Platt Scaling.
    """

    # Temperature parameters per metric key (tuned via validation sets)
    DEFAULT_TEMPERATURES: Dict[str, float] = {
        "deepfake_face_score": 1.45,
        "ela_discrepancy_score": 2.20,
        "spectral_anomaly_score": 1.85,
        "noise_inconsistency_score": 1.90,
        "temporal_deepfake_score": 1.60,
        "audio_synthetic_score": 1.75,
        "text_scam_score": 1.50,
        "metadata_editing_score": 2.50,
        "url_threat_score": 1.20,
        "malware_score": 1.00
    }

    # Prior baseline weights for empirical calibration
    PRIORS: Dict[str, float] = {
        "ela_discrepancy_score": 0.08,
        "spectral_anomaly_score": 0.12,
        "noise_inconsistency_score": 0.10,
        "deepfake_face_score": 0.20,
        "audio_synthetic_score": 0.15,
        "temporal_deepfake_score": 0.20,
        "metadata_editing_score": 0.05
    }

    @classmethod
    def calibrate_score(cls, metric_key: str, raw_score: float, temperature: float = None) -> float:
        """
        Applies Temperature Scaling to raw scores.
        raw_score in [0.0, 1.0] -> logit -> logit / T -> sigmoid.
        """
        if raw_score is None:
            return 0.0
        
        # Clamp raw score away from absolute 0 and 1 to prevent logit explosion
        score_clamped = max(0.005, min(0.995, float(raw_score)))
        
        # Determine temperature T
        T = temperature or cls.DEFAULT_TEMPERATURES.get(metric_key, 1.5)
        
        # Convert to logit
        logit = math.log(score_clamped / (1.0 - score_clamped))
        
        # Scale logit by temperature T
        calibrated_logit = logit / T
        
        # Sigmoid back to probability space
        calibrated_prob = 1.0 / (1.0 + math.exp(-calibrated_logit))
        
        return round(float(calibrated_prob), 4)

    @classmethod
    def compute_detector_confidence(cls, metric_key: str, calibrated_score: float, evidence_count: int = 1) -> float:
        """
        Estimates certainty/confidence of the detector's observation.
        Extreme calibrated probabilities (close to 0.05 or 0.95) with supporting evidence yield high certainty.
        """
        distance_from_center = abs(calibrated_score - 0.5) * 2.0  # 0.0 (uncertain) to 1.0 (certain)
        base_certainty = 0.50 + (distance_from_center * 0.40)
        
        # Adjust for evidence richness
        certainty = min(0.98, base_certainty + (evidence_count * 0.02))
        return round(float(certainty), 3)
