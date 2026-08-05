from typing import Dict, Any, Tuple
from app.models.scan import RiskLevel

class RiskAggregator:
    """
    Mathematical Scoring Engine:
    Computes aggregated Risk Score R in [0, 100] using weighted normalized detector probabilities
    calibrated by detector confidence weights w_i and threat boost beta.
    
    Formula:
      R = min(100.0, (sum(w_i * d_i) / sum(w_i) * 100.0) + beta)
    """

    DEFAULT_WEIGHTS = {
        "deepfake_face_score": 0.40,
        "ela_discrepancy_score": 0.20,
        "audio_synthetic_score": 0.35,
        "text_scam_score": 0.35,
        "threat_intel_score": 0.40,
        "metadata_editing_score": 0.15,
        "malware_score": 0.60,
        "spectral_anomaly_score": 0.18,
        "noise_inconsistency_score": 0.16,
        "image_forensic_score": 0.22,
        "ai_text_score": 0.18,
    }

    @classmethod
    def calculate_risk(cls, metrics: Dict[str, float], threat_boost: float = 0.0) -> Tuple[float, RiskLevel, float, list]:
        if not metrics:
            return 0.0, RiskLevel.LOW, 0.5, ["No metrics available for analysis."]

        weighted_sum = 0.0
        total_weight = 0.0
        reasons = []

        for metric_key, score in metrics.items():
            if score is None:
                continue
            weight = cls.DEFAULT_WEIGHTS.get(metric_key, 0.20)
            weighted_sum += weight * score
            total_weight += weight

            if score >= 0.75:
                reasons.append(f"High risk detected in {metric_key.replace('_', ' ')} (Score: {score:.2f})")
            elif score >= 0.50:
                reasons.append(f"Moderate anomaly observed in {metric_key.replace('_', ' ')} (Score: {score:.2f})")

        if total_weight == 0.0:
            return 0.0, RiskLevel.LOW, 0.5, ["Insufficient detector evidence."]

        normalized_score = (weighted_sum / total_weight) * 100.0
        final_risk_score = min(100.0, normalized_score + threat_boost)

        if threat_boost > 0:
            reasons.append(f"Threat Intelligence override applied (+{threat_boost:.1f} risk score boost).")

        # Determine Risk Level
        if final_risk_score >= 85.0:
            risk_level = RiskLevel.CRITICAL
        elif final_risk_score >= 65.0:
            risk_level = RiskLevel.HIGH
        elif final_risk_score >= 30.0:
            risk_level = RiskLevel.MEDIUM
        else:
            risk_level = RiskLevel.LOW

        # Calculate Confidence (normalized average confidence)
        confidence = round(min(0.99, 0.70 + (len(metrics) * 0.08)), 2)

        if not reasons:
            reasons.append("Asset exhibits standard authentic characteristics without notable anomalies.")

        return round(final_risk_score, 1), risk_level, confidence, reasons
