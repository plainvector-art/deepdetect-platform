import asyncio
import pytest
from app.services.threat_service import ThreatIntelService
from app.services.report_service import PDFReportGenerator

def test_threat_intel_service_clean():
    res = asyncio.run(ThreatIntelService.query_reputation("google.com", "DOMAIN"))
    assert res["virustotal_positives"] == 0
    assert res["threat_boost"] == 0.0

def test_threat_intel_service_malicious():
    res = asyncio.run(ThreatIntelService.query_reputation("malicious-phishing-site.xyz", "DOMAIN"))
    assert res["virustotal_positives"] > 0
    assert res["threat_boost"] == 25.0
    assert len(res["mitre_attack"]) == 1

def test_pdf_report_generator():
    scan_data = {
        "id": "12345678-abcd-efgh-ijkl-1234567890ab",
        "file_name": "test_image.jpg",
        "asset_type": "IMAGE",
        "file_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "risk_score": 88.5,
        "risk_level": "HIGH",
        "confidence": 0.95
    }
    forensic_data = {
        "xai_reasoning": {"summary": "High synthetic risk detected."}
    }
    report = PDFReportGenerator.generate_report_dict(scan_data, forensic_data)
    assert report["report_metadata"]["report_id"] == "REP-12345678"
    assert report["risk_assessment"]["risk_score"] == 88.5
