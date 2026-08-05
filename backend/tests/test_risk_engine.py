import pytest
from app.services.risk_aggregator import RiskAggregator
from app.models.scan import RiskLevel

def test_risk_aggregator_low_risk():
    metrics = {
        "ela_discrepancy_score": 0.1,
        "metadata_editing_score": 0.0
    }
    score, level, confidence, reasons = RiskAggregator.calculate_risk(metrics)
    assert score < 30.0
    assert level == RiskLevel.LOW
    assert confidence > 0.5

def test_risk_aggregator_high_risk():
    metrics = {
        "deepfake_face_score": 0.95,
        "ela_discrepancy_score": 0.85,
        "metadata_editing_score": 0.85
    }
    score, level, confidence, reasons = RiskAggregator.calculate_risk(metrics)
    assert score >= 65.0
    assert level in [RiskLevel.HIGH, RiskLevel.CRITICAL]
    assert len(reasons) >= 2

def test_risk_aggregator_threat_boost():
    metrics = {
        "text_scam_score": 0.60
    }
    score_normal, _, _, _ = RiskAggregator.calculate_risk(metrics, threat_boost=0.0)
    score_boosted, level_boosted, _, reasons = RiskAggregator.calculate_risk(metrics, threat_boost=25.0)
    
    assert score_boosted == min(100.0, score_normal + 25.0)
    assert "Threat Intelligence override applied" in "".join(reasons)
