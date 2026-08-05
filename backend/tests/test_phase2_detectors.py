import asyncio
import pytest
from app.ai.image.deepfake_face_detector import DeepfakeFaceDetector
from app.ai.audio.speechbrain_wrapper import SpeechBrainAudioDetector
from app.ai.video.temporal_analyzer import TemporalVideoAnalyzer
from app.ai.text.scam_classifier import TextScamClassifier
from app.ai.network.url_scanner import URLScanner

def test_text_scam_classifier_phishing():
    classifier = TextScamClassifier()
    res = asyncio.run(classifier.analyze("URGENT: Action required! Your bank account is suspended. Send gift card details immediately to verify."))
    assert res["text_scam_score"] >= 0.85
    assert res["scam_category"] == "BEC_FINANCIAL_SCAM"
    assert len(res["indicators"]) >= 2

def test_url_scanner_ip_target():
    scanner = URLScanner()
    res = asyncio.run(scanner.analyze("http://192.168.1.100/login.php"))
    assert res["threat_intel_score"] >= 0.40
    assert len(res["indicators"]) >= 1

def test_speechbrain_detector():
    detector = SpeechBrainAudioDetector()
    res = asyncio.run(detector.analyze("non_existent_audio.wav"))
    assert "audio_synthetic_score" in res
