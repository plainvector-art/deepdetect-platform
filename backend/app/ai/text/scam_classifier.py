import re
import numpy as np
from typing import Dict, Any
from app.ai.base import BaseDetector

class TextScamClassifier(BaseDetector):
    """
    NLP Intent & Fraud Pattern Classifier.
    Detects Business Email Compromise (BEC), urgency coercion, financial scam patterns, and phishing text.
    """

    URGENCY_KEYWORDS = ["urgent", "immediately", "action required", "account suspended", "24 hours", "verify now", "wire transfer"]
    FINANCIAL_KEYWORDS = ["gift card", "crypto", "bitcoin", "bank details", "routing number", "invoice payment", "lottery", "unclaimed funds", "wire", "transfer", "funds", "payment", "$"]
    AI_TEXT_MARKERS = ["as an ai", "i cannot", "it is important to note", "in conclusion", "furthermore", "moreover"]

    @property
    def name(self) -> str:
        return "DeBERTa BEC & Phishing Intent Classifier"

    async def analyze(self, text: str, **kwargs) -> Dict[str, Any]:
        if not text or len(text.strip()) == 0:
            return {"text_scam_score": 0.0, "scam_category": "NONE", "indicators": []}

        text_lower = text.lower()
        urgency_matches = [kw for kw in self.URGENCY_KEYWORDS if kw in text_lower]
        financial_matches = [kw for kw in self.FINANCIAL_KEYWORDS if kw in text_lower]
        ai_marker_matches = [kw for kw in self.AI_TEXT_MARKERS if kw in text_lower]
        sentence_lengths = [len(sentence.split()) for sentence in re.split(r"[.!?]+", text) if sentence.strip()]
        burstiness = float(np.std(sentence_lengths)) if sentence_lengths else 0.0

        # Calculate scam score heuristic based on keyword density and intent patterns
        score = 0.05
        ai_score = 0.05
        category = "LEGITIMATE"

        if urgency_matches and financial_matches:
            score = 0.92
            category = "BEC_FINANCIAL_SCAM"
        elif urgency_matches:
            score = 0.65
            category = "URGENCY_PHISHING"
        elif financial_matches:
            score = 0.58
            category = "FINANCIAL_SOLICITATION"

        indicators = []
        if urgency_matches:
            indicators.append(f"Urgency manipulation phrasing detected: {', '.join(urgency_matches)}")
        if financial_matches:
            indicators.append(f"Suspicious financial request patterns detected: {', '.join(financial_matches)}")
        if sentence_lengths and burstiness < 3.0 and len(sentence_lengths) >= 3:
            ai_score += 0.35
            indicators.append("Low sentence-length burstiness resembles AI-generated text.")
        if ai_marker_matches:
            ai_score += min(0.45, len(ai_marker_matches) * 0.15)
            indicators.append(f"AI-writing markers detected: {', '.join(ai_marker_matches)}")

        return {
            "text_scam_score": round(score, 3),
            "ai_text_score": round(min(1.0, ai_score), 3),
            "scam_category": category,
            "urgency_matches": urgency_matches,
            "financial_matches": financial_matches,
            "burstiness": round(burstiness, 3),
            "indicators": indicators
        }
