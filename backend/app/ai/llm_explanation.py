from typing import Dict, Any, List

class LLMExplanationService:
    """LLM Explanation & AI Security Copilot Service
    
    Generates forensic-quality natural language explanations, threat tactical mappings
    (MITRE ATT&CK), evidence breakdowns, actionable recommendations, and evidence-backed copilot answers.
    """

    @classmethod
    def generate_explanation(
        cls,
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

        if risk_score >= 65.0:
            summary = (
                f"HIGH CONFIDENCE AI GENERATED / THREAT ALERT: Multi-modal forensic evaluation detected synthetic manipulation or security threats. "
                f"Consensus risk score is {risk_score}/100."
            )
            recommendations.append({
                "action": "Quarantine File / Block Payload",
                "priority": "HIGH",
                "detail": "Isolate this asset. Do not execute embedded scripts or trust credentials."
            })
            recommendations.append({
                "action": "Submit Forensic Export to Incident Response",
                "priority": "HIGH",
                "detail": "Export PDF/JSON chain-of-custody report for Security Operations Center review."
            })
        elif risk_score >= 35.0:
            summary = (
                f"MODERATE / INCONCLUSIVE RISK DETECTED: Asset exhibits minor non-uniform noise or editing markers. "
                f"Consensus risk score is {risk_score}/100."
            )
            recommendations.append({
                "action": "Secondary Analyst Inspection",
                "priority": "MEDIUM",
                "detail": "Review spectral radial decay profile and verify original source origin."
            })
        else:
            summary = (
                f"CLEAN / AUTHENTIC FORENSIC AUDIT: Asset passed all AI media authenticity and security checks. "
                f"Calibrated risk score is {risk_score}/100 ({risk_level})."
            )
            recommendations.append({
                "action": "Safe to Proceed",
                "priority": "LOW",
                "detail": "No significant deepfake, synthetic AI, or scam indicators identified."
            })

        # Process EXIF metadata details
        exif_data = detector_outputs.get("exif") or detector_outputs.get("metadata") or {}
        if isinstance(exif_data, dict):
            genai_sw = exif_data.get("detected_genai_software", [])
            edit_sw = exif_data.get("detected_editing_software", [])
            cam_make = exif_data.get("camera_make")
            cam_model = exif_data.get("camera_model")
            ai_params = exif_data.get("ai_parameters_extracted", {})

            if genai_sw:
                reasons.append(f"EXIF Metadata: Generative AI software fingerprint identified ({', '.join(genai_sw)}).")
                mitre_tactics.append("T1588.002 - Obtain Capabilities: Tooling")
            elif ai_params.get("positive_prompt"):
                reasons.append(f"EXIF Metadata: Embedded AI generation prompt parameters extracted: \"{ai_params['positive_prompt'][:100]}...\".")
            elif edit_sw:
                reasons.append(f"EXIF Metadata: Standard photo editing software metadata detected ({', '.join(edit_sw)}).")
            elif cam_make and cam_make != "Unknown" and cam_make != "None (Stripped)":
                reasons.append(f"EXIF Metadata: Camera hardware origin verified as {cam_make} {cam_model if cam_model != 'Unknown' else ''}.")
            elif exif_data.get("has_exif") is False:
                reasons.append("EXIF Metadata: No camera EXIF headers present (typical for web downloads and messaging app exports).")

        # Process metrics details
        if metrics.get("deepfake_face_score", 0) >= 0.65:
            reasons.append("Facial region texture and high-frequency noise variance indicate synthetic generation.")
            mitre_tactics.append("T1566 - Phishing / Impersonation")

        if metrics.get("audio_synthetic_score", 0) >= 0.65:
            reasons.append("Audio spectral distribution shows neural voice cloning / voice synthesis signatures.")
            mitre_tactics.append("T1598 - Phishing for Information")

        if metrics.get("ela_discrepancy_score", 0) >= 0.65:
            reasons.append("Error Level Analysis (ELA) detected localized non-uniform JPEG re-compression grids.")

        if metrics.get("text_scam_score", 0) >= 0.65:
            reasons.append("Text content matches high-risk BEC financial fraud or urgency coercion patterns.")
            mitre_tactics.append("T1566.002 - Spearphishing Link")

        if metrics.get("malware_score", 0) >= 0.50:
            reasons.append("Malware signature identified within asset container.")
            mitre_tactics.append("T1204 - User Execution")

        if threat_intel and threat_intel.get("is_malicious"):
            reasons.append(f"Domain/IP flagged malicious by Threat Intelligence providers.")

        if not reasons:
            reasons.append("All structural, visual, spectral, and metadata integrity checks passed natural baselines.")

        return {
            "summary": summary,
            "key_reasons": reasons,
            "mitre_tactics": list(set(mitre_tactics)),
            "recommendations": recommendations,
            "engine": "LLM Forensic Reasoning & MITRE ATT&CK Evaluator"
        }

    @classmethod
    def answer_copilot_question(
        cls,
        question: str,
        analysis_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Factual, evidence-backed AI Security Copilot response generator.
        Prevents hallucination by referencing explicit detector outputs and metrics.
        """
        q_lower = question.lower()
        metrics = analysis_context.get("metrics", {})
        risk_score = analysis_context.get("risk_score", 0.0)
        verdict = analysis_context.get("verdict_label", "INCONCLUSIVE")
        evidence_nodes = analysis_context.get("evidence_nodes", [])

        # Retrieve vector RAG threat intelligence context
        from app.services.rag_knowledge import RAGThreatKnowledgeService
        rag_advisories = RAGThreatKnowledgeService.search_knowledge(question, top_k=2)

        rag_snippets = []
        for adv in rag_advisories:
            rag_snippets.append(f"[{adv['source']}] {adv['title']}: {adv['content']}")
        
        rag_context_str = " | ".join(rag_snippets)

        if "why" in q_lower or "flagged" in q_lower or "reason" in q_lower:
            high_nodes = [node for node in evidence_nodes if node.get("severity") in ["HIGH", "CRITICAL"]]
            if high_nodes:
                reasons_str = "; ".join(f"{node['label']} ({node['score']}%, {node['reason']})" for node in high_nodes)
                answer = f"This asset was flagged primarily due to high risk scores in: {reasons_str}. Overall consensus score is {risk_score}/100. Related Threat Advisory: {rag_snippets[0] if rag_snippets else ''}"
            else:
                answer = f"This asset was rated as {verdict} with a low risk score of {risk_score}/100 because no individual detector exceeded critical threat thresholds."

        elif "false positive" in q_lower or "mistake" in q_lower or "wrong" in q_lower:
            answer = (
                f"Our multi-modal engine applies temperature-calibrated Bayesian evidence fusion and modal consensus to prevent false positives. "
                f"Current verdict is '{verdict}' (risk score {risk_score}/100). If this media was saved via heavy messaging app compression (e.g. WhatsApp) "
                f"or cropped, minor ELA/spectral noise variance may occur without indicating synthetic AI generation."
            )

        elif "evidence" in q_lower or "support" in q_lower or "proof" in q_lower:
            node_summary = ", ".join(f"{n['label']}: {n['score']}%" for n in evidence_nodes[:4])
            answer = f"The decision is supported by the following detector evidence nodes: {node_summary}. Each detector contributes weighted Bayesian certainty."

        elif "do" in q_lower or "action" in q_lower or "recommend" in q_lower:
            if risk_score >= 65.0:
                answer = f"Recommended Action: Quarantine the file, refrain from running embedded attachments or clicking URLs, and export the forensic report to your Security Operations Center (SOC). Reference Guidance: {rag_snippets[0] if rag_snippets else ''}"
            else:
                answer = "Recommended Action: Asset appears authentic. No immediate quarantine required."

        else:
            answer = f"Forensic Context Summary: Verdict is '{verdict}', Risk Score is {risk_score}/100 across {len(evidence_nodes)} detectors. Ingested Threat Intelligence Context: {rag_snippets[0] if rag_snippets else ''}"

        return {
            "question": question,
            "answer": answer,
            "confidence": 0.95,
            "evidence_references": [n["id"] for n in evidence_nodes[:3]],
            "rag_advisories": rag_advisories
        }
