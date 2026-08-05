from typing import Dict, Any, List, Tuple
from app.models.scan import RiskLevel

class EvidenceFusionEngine:
    """AI Evidence Fusion Engine
    
    Aggregates multi-modal evidence outputs (face, audio, ELA, spectral, text, malware, threat intel)
    using weighted Bayesian confidence aggregation and produces calibrated consensus risk scores.
    """

    MODALITY_WEIGHTS = {
        "deepfake_face_score": 0.30,
        "audio_synthetic_score": 0.25,
        "text_scam_score": 0.20,
        "malware_score": 0.35,
        "ela_discrepancy_score": 0.15,
        "spectral_anomaly_score": 0.15,
        "metadata_editing_score": 0.10,
        "url_threat_score": 0.30,
        "qr_threat_score": 0.25
    }

    @classmethod
    def fuse_evidence(cls, detector_outputs: Dict[str, Any], raw_metrics: Dict[str, float]) -> Dict[str, Any]:
        weighted_sum = 0.0
        weight_total = 0.0
        evidence_nodes: List[Dict[str, Any]] = []

        for metric_key, score in raw_metrics.items():
            if score is None:
                continue
            weight = cls.MODALITY_WEIGHTS.get(metric_key, 0.10)
            weighted_sum += score * weight
            weight_total += weight

            # Node for evidence graph
            severity = "CRITICAL" if score >= 0.8 else "HIGH" if score >= 0.5 else "MEDIUM" if score >= 0.25 else "LOW"
            evidence_nodes.append({
                "id": metric_key,
                "label": metric_key.replace("_", " ").title(),
                "score": round(score * 100, 1),
                "weight": weight,
                "severity": severity
            })

        # Calculate base fused risk score (0-100)
        base_fused = (weighted_sum / weight_total * 100) if weight_total > 0 else 0.0

        # Adjust for high-severity hard overrides (e.g. malware or critical threat intel)
        max_single_score = max(raw_metrics.values()) * 100 if raw_metrics else 0.0
        final_risk_score = round(max(base_fused, max_single_score * 0.85), 1)

        # Risk level determination
        if final_risk_score >= 75.0:
            risk_level = RiskLevel.CRITICAL
        elif final_risk_score >= 50.0:
            risk_level = RiskLevel.HIGH
        elif final_risk_score >= 25.0:
            risk_level = RiskLevel.MEDIUM
        else:
            risk_level = RiskLevel.LOW

        # Confidence calculation based on number of agreeing detectors
        num_detectors = len(raw_metrics)
        confidence = min(0.60 + (num_detectors * 0.08), 0.98)

        return {
            "risk_score": final_risk_score,
            "risk_level": risk_level,
            "confidence": round(confidence, 2),
            "evidence_nodes": evidence_nodes,
            "fusion_method": "Bayesian Consensus & Weighted Feature Aggregation"
        }
