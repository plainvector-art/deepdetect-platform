import pytest
import asyncio
import base64
from app.ai.fusion import EvidenceFusionEngine
from app.models.scan import RiskLevel, AssetType
from app.services.model_registry import ModelRegistryService
from app.api.v1.endpoints.scans import _decode_base64_payload
from app.ai.pipeline import MultiModalForensicPipeline

def test_fusion_strategies():
    raw_metrics = {
        "deepfake_face_score": 0.90,
        "ela_discrepancy_score": 0.80,
        "spectral_anomaly_score": 0.10,
        "noise_inconsistency_score": 0.20
    }
    detector_outputs = {
        "face": {"deepfake_face_score": 0.90, "indicators": ["Facial blur detected"]},
        "ela": {"ela_discrepancy_score": 0.80}
    }

    # Test Bayesian
    bayesian_res = EvidenceFusionEngine.fuse_evidence(detector_outputs, raw_metrics, strategy="bayesian")
    assert "risk_score" in bayesian_res
    assert bayesian_res["strategy"] == "bayesian"

    # Test Voting (2 fake scores >=0.5, 2 real scores <0.5 -> 50%)
    voting_res = EvidenceFusionEngine.fuse_evidence(detector_outputs, raw_metrics, strategy="voting")
    assert voting_res["risk_score"] == 50.0
    assert voting_res["strategy"] == "voting"

    # Test Averaging ((0.9 + 0.8 + 0.1 + 0.2) / 4 = 0.5 -> 50%)
    averaging_res = EvidenceFusionEngine.fuse_evidence(detector_outputs, raw_metrics, strategy="averaging")
    assert averaging_res["risk_score"] == 50.0
    assert averaging_res["strategy"] == "averaging"

    # Test Ensemble
    ensemble_res = EvidenceFusionEngine.fuse_evidence(detector_outputs, raw_metrics, strategy="ensemble")
    assert "risk_score" in ensemble_res
    assert ensemble_res["strategy"] == "ensemble"

def test_base64_decoding_helper():
    raw_text = "Hello DeepDetect AI platform!"
    encoded = base64.b64encode(raw_text.encode()).decode()
    data_url = f"data:text/plain;base64,{encoded}"

    # Test raw base64 string
    b_bytes, mime = _decode_base64_payload(encoded)
    assert b_bytes.decode() == raw_text

    # Test Data URL
    b_bytes2, mime2 = _decode_base64_payload(data_url)
    assert b_bytes2.decode() == raw_text
    assert mime2 == "text/plain"

def test_model_registry():
    models = ModelRegistryService.get_registered_models()
    assert len(models) >= 5
    ids = [m["model_id"] for m in models]
    assert "insightface_deepfakebench_v2" in ids
    assert "deberta_bec_phishing_v2" in ids

def test_pipeline_fusion_integration():
    pipeline = MultiModalForensicPipeline()
    res = asyncio.run(pipeline.analyze_text("URGENT: Transfer funds immediately to new bank account", fusion_strategy="voting"))
    assert res["fusion_strategy"] == "voting"
    assert "risk_score" in res
    assert "verdict_label" in res
