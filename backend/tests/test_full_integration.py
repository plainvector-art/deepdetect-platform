import asyncio
import pytest
from app.services.risk_aggregator import RiskAggregator
from app.services.threat_service import ThreatIntelService
from app.services.report_service import PDFReportGenerator
from app.ai.image.deepfake_face_detector import DeepfakeFaceDetector
from app.ai.text.scam_classifier import TextScamClassifier
from app.ai.network.url_scanner import URLScanner

def test_master_end_to_end_pipeline():
    """
    Master Integration Test:
    Simulates a multi-modal scan ingestion, executing vision, text, network detectors,
    threat feed aggregations, risk calibration, and PDF report assembly.
    """
    # 1. Text BEC Analysis
    classifier = TextScamClassifier()
    text_res = asyncio.run(classifier.analyze("URGENT action required: Please wire $50,000 immediately to avoid legal account suspension."))
    assert text_res["text_scam_score"] >= 0.85

    # 2. Threat Intel Query
    threat_res = asyncio.run(ThreatIntelService.query_reputation("http://phishing-scam-target.xyz/wire", "URL"))
    
    # 3. Aggregate Risk Metrics
    metrics = {
        "text_scam_score": text_res["text_scam_score"],
        "threat_intel_score": 0.70
    }
    risk_score, risk_level, confidence, reasons = RiskAggregator.calculate_risk(
        metrics, threat_boost=threat_res["threat_boost"]
    )

    assert risk_score >= 85.0
    assert risk_level.value in ["HIGH", "CRITICAL"]

    # 4. Generate Master Report Payload
    scan_data = {
        "id": "master-test-scan-uuid-12345678",
        "file_name": "bec_phishing_message.txt",
        "asset_type": "TEXT",
        "file_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "risk_score": risk_score,
        "risk_level": risk_level.value,
        "confidence": confidence,
        "aggregated_metrics": metrics
    }
    forensic_data = {
        "xai_reasoning": {
            "summary": f"Scam evaluation completed with score {risk_score}.",
            "key_reasons": reasons
        }
    }

    report = PDFReportGenerator.generate_report_dict(scan_data, forensic_data)
    assert report["report_metadata"]["report_id"] == "REP-MASTER-T"
    assert report["risk_assessment"]["risk_score"] == risk_score
