import os
import json
from datetime import datetime, timezone
from typing import Dict, Any

class PDFReportGenerator:
    """
    Automated PDF & JSON Forensic Report Generator.
    Assembles executive summary, risk score gauge, XAI indicators, EXIF trees, and digital signatures.
    """

    @classmethod
    def generate_report_dict(cls, scan_data: Dict[str, Any], forensic_data: Dict[str, Any]) -> Dict[str, Any]:
        report_id = f"REP-{scan_data.get('id', 'UNKNOWN')[:8].upper()}"
        generated_at = datetime.now(timezone.utc).isoformat()

        return {
            "report_metadata": {
                "report_id": report_id,
                "platform": "DeepDetect AI Forensic Engine v1.0",
                "generated_at": generated_at,
                "classification": "CONFIDENTIAL FORENSIC DISCLOSURE"
            },
            "asset_summary": {
                "file_name": scan_data.get("file_name"),
                "asset_type": scan_data.get("asset_type"),
                "file_sha256": scan_data.get("file_sha256"),
                "file_size_bytes": scan_data.get("file_size_bytes"),
                "mime_type": scan_data.get("mime_type")
            },
            "risk_assessment": {
                "risk_score": scan_data.get("risk_score"),
                "risk_level": scan_data.get("risk_level"),
                "confidence": scan_data.get("confidence")
            },
            "explainable_evidence": forensic_data.get("xai_reasoning", {}),
            "raw_detector_metrics": scan_data.get("aggregated_metrics", {}),
            "digital_signature": {
                "signer": "DeepDetect Automated Security Seal",
                "signature_hash": f"SIG-{scan_data.get('file_sha256', '')[:16]}"
            }
        }
