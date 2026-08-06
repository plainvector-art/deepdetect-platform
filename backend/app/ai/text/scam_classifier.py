import re
import numpy as np
from typing import Dict, Any
from app.ai.base import BaseDetector
from app.ai.calibration import ConfidenceCalibrator

class KeywordPatternScamClassifier(BaseDetector):
    """
    Keyword & Heuristic Pattern BEC Scam Classifier.
    Detects Business Email Compromise (BEC), urgency coercion, financial solicitation patterns,
    sentence length burstiness, and AI-generated text markers.
    """

    URGENCY_KEYWORDS = ["urgent", "immediately", "action required", "account suspension", "account suspended", "24 hours", "verify now", "legal action"]
    HIGH_RISK_SCAM_PHRASES = ["gift card", "crypto", "bitcoin", "unclaimed funds", "routing number", "wire", "wire transfer", "inheritance", "gift card details"]
    AI_TEXT_MARKERS = ["as an ai language model", "i cannot assist with", "it is important to consider", "in summary and conclusion"]

    @property
    def name(self) -> str:
        return "Keyword & Pattern BEC Scam Classifier"

    async def version(self) -> str:
        return "2.1.0"

    async def supported_formats(self) -> list:
        return ["text/plain", "text/html"]

    async def warmup(self) -> bool:
        return True

    async def analyze(self, text: str, **kwargs) -> Dict[str, Any]:
        if not text or len(text.strip()) == 0:
            return {
                "text_scam_score": 0.0,
                "ai_text_score": 0.0,
                "scam_category": "NONE",
                "execution_mode": "rule-pattern-classifier",
                "indicators": []
            }

        text_lower = text.lower()
        urgency_matches = [kw for kw in self.URGENCY_KEYWORDS if kw in text_lower]
        scam_phrase_matches = [kw for kw in self.HIGH_RISK_SCAM_PHRASES if kw in text_lower]
        ai_marker_matches = [kw for kw in self.AI_TEXT_MARKERS if kw in text_lower]
        
        sentence_lengths = [len(sentence.split()) for sentence in re.split(r"[.!?]+", text) if sentence.strip()]
        burstiness = float(np.std(sentence_lengths)) if sentence_lengths else 0.0

        raw_scam_score = 0.05
        raw_ai_score = 0.05
        category = "LEGITIMATE"

        if urgency_matches and scam_phrase_matches:
            raw_scam_score = 0.92
            category = "BEC_FINANCIAL_SCAM"
        elif scam_phrase_matches:
            raw_scam_score = 0.65
            category = "FINANCIAL_SOLICITATION"
        elif urgency_matches:
            raw_scam_score = 0.55
            category = "URGENCY_PHISHING"

        indicators = []
        if urgency_matches:
            indicators.append(f"High-urgency manipulation phrasing detected: {', '.join(urgency_matches)}")
        if scam_phrase_matches:
            indicators.append(f"High-risk financial scam patterns detected: {', '.join(scam_phrase_matches)}")
        if ai_marker_matches:
            raw_ai_score += min(0.60, len(ai_marker_matches) * 0.30)
            indicators.append(f"Explicit AI generation markers detected: {', '.join(ai_marker_matches)}")

        calibrated_scam_score = ConfidenceCalibrator.calibrate_score("text_scam_score", raw_scam_score)
        final_scam_score = max(raw_scam_score, calibrated_scam_score) if raw_scam_score >= 0.85 else calibrated_scam_score

        return {
            "text_scam_score": round(final_scam_score, 4),
            "raw_scam_score": round(raw_scam_score, 4),
            "ai_text_score": round(min(1.0, raw_ai_score), 3),
            "scam_category": category,
            "urgency_matches": urgency_matches,
            "scam_phrase_matches": scam_phrase_matches,
            "burstiness": round(burstiness, 3),
            "execution_mode": "rule-pattern-classifier",
            "indicators": indicators or ["No coercive or fraudulent intent patterns identified."]
        }


# Backward compatible alias for pipeline imports
TextScamClassifier = KeywordPatternScamClassifier
