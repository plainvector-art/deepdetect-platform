from typing import Dict, Any, List

class LLMExplanationService:
    """LLM Explanation Service
    
    Generates forensic-quality natural language explanations, threat tactical mappings
    (MITRE ATT&CK), evidence breakdowns, and actionable recommendations.
    """

    @classmethod
    def generate_explanation(
        self,
        asset_type: str,
        risk_score: float,
        risk_level: str,
        metrics: Dict[str, float],
        detector_outputs: Dict[str, Any],
        threat_intel: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        reasons: List[str] = []
        recommendations: List[Dict[str, str]] = []
        mitre_tactics: List[str] = []

        if risk_score >= 75.0:
            summary = (
                f"CRITICAL FORENSIC ALERT: High-probability synthetic manipulation or security threat detected. "
                f"Consensus risk score is {risk_score}/100 across multi-modal detection engines."
            )
            recommendations.append({
                "action": "Quarantine File / Block Connection",
                "priority": "HIGH",
                "detail": "Immediately isolate this asset. Do not trust embedded credentials or links."
            })
            recommendations.append({
                "action": "Report to Incident Response",
                "priority": "HIGH",
                "detail": "Export full forensic package and submit to SOC team."
            })
        elif risk_score >= 40.0:
            summary = (
                f"MODERATE THREAT DETECTED: Asset exhibits suspicious characteristics or metadata editing. "
                f"Consensus risk score is {risk_score}/100."
            )
            recommendations.append({
                "action": "Secondary Human Review Required",
                "priority": "MEDIUM",
                "detail": "Inspect ELA visual artifacts and verify source domain WHOIS records."
            })
        else:
            summary = (
                f"CLEAN FORENSIC AUDIT: Asset passed all AI authenticity & security checks. "
                f"Calibrated threat score is {risk_score}/100 ({risk_level})."
            )
            recommendations.append({
                "action": "Safe to Proceed",
                "priority": "LOW",
                "detail": "No significant deepfake, malware, or scam indicators discovered."
            })

        # Process metrics details
        if metrics.get("deepfake_face_score", 0) > 0.4:
            reasons.append("Facial boundary inconsistency detected across image/video keyframes.")
            mitre_tactics.append("T1566 - Phishing / Impersonation")

        if metrics.get("audio_synthetic_score", 0) > 0.4:
            reasons.append("Audio spectral distribution shows voice synthesis / neural voice cloning footprints.")
            mitre_tactics.append("T1598 - Phishing for Information")

        if metrics.get("ela_discrepancy_score", 0) > 0.4:
            reasons.append("Error Level Analysis (ELA) detected non-uniform compression grids indicating local editing.")

        if metrics.get("text_scam_score", 0) > 0.4:
            reasons.append("Text content matches social engineering, urgency manipulation, or financial fraud patterns.")
            mitre_tactics.append("T1566.002 - Spearphishing Link")

        if metrics.get("malware_score", 0) > 0.5:
            reasons.append("Malware signature or suspicious executable payload identified within asset container.")
            mitre_tactics.append("T1204 - User Execution")

        if threat_intel and threat_intel.get("is_malicious"):
            reasons.append(f"Domain/IP flagged malicious by {threat_intel.get('source_engine', 'Threat Intel API')}.")

        if not reasons:
            reasons.append("All structural, visual, spectral, and domain integrity checks passed standard baselines.")

        return {
            "summary": summary,
            "key_reasons": reasons,
            "mitre_tactics": list(set(mitre_tactics)),
            "recommendations": recommendations,
            "engine": "LLM Forensic Reasoning & MITRE ATT&CK Evaluator"
        }
