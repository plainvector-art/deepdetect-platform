from typing import Any, Dict, List

from app.ai.audio.speechbrain_wrapper import SpeechBrainAudioDetector
from app.ai.audio.whisper_transcriber import WhisperTranscriber
from app.ai.image.deepfake_face_detector import DeepfakeFaceDetector
from app.ai.image.ela_analyzer import ELADetector
from app.ai.image.gradcam_renderer import GradCAMRenderer
from app.ai.image.ai_transformer_detector import VisionTransformerAIDetector
from app.ai.image.noise_analyzer import SensorNoiseAnalyzer
from app.ai.image.jpeg_analyzer import JPEGQuantizationAnalyzer

from app.ai.image.spectral_forensics import SpectralForensicsDetector
from app.ai.malware.clamav_scanner import ClamAVScanner
from app.ai.metadata.exif_analyzer import EXIFDetector
from app.ai.ocr.paddleocr_wrapper import PaddleOCRDetector
from app.ai.text.scam_classifier import TextScamClassifier
from app.ai.video.temporal_analyzer import TemporalVideoAnalyzer
from app.models.scan import AssetType
from app.services.risk_aggregator import RiskAggregator
from app.ai.fusion import EvidenceFusionEngine
from app.ai.llm_explanation import LLMExplanationService
from app.services.threat_intel import ThreatIntelligenceService


class MultiModalForensicPipeline:
    """Runs the best available detector set for each modality, performs Threat Intelligence lookup,
    and normalizes evidence using the Evidence Fusion Engine & LLM Explanation Service.
    """

    def __init__(self) -> None:
        self.ela = ELADetector()
        self.exif = EXIFDetector()
        self.face = DeepfakeFaceDetector()
        self.gradcam = GradCAMRenderer()
        self.spectral = SpectralForensicsDetector()
        self.ocr = PaddleOCRDetector()
        self.audio = SpeechBrainAudioDetector()
        self.whisper = WhisperTranscriber()
        self.video = TemporalVideoAnalyzer()
        self.text = TextScamClassifier()
        self.malware = ClamAVScanner()
        self.vit = VisionTransformerAIDetector()
        self.noise = SensorNoiseAnalyzer()
        self.jpeg = JPEGQuantizationAnalyzer()

    async def analyze_file(self, file_path: str, asset_type: AssetType, file_name: str, fusion_strategy: str = "bayesian") -> Dict[str, Any]:
        detector_outputs: Dict[str, Any] = {}
        metrics: Dict[str, float] = {}
        reasons: List[str] = []

        malware = await self.malware.analyze(file_path)
        detector_outputs["clamav"] = malware
        metrics["malware_score"] = malware.get("malware_score", 0.0)

        if asset_type == AssetType.IMAGE:
            detector_outputs["ela"] = await self.ela.analyze(file_path)
            detector_outputs["exif"] = await self.exif.analyze(file_path)
            detector_outputs["face"] = await self.face.analyze(file_path)
            detector_outputs["ocr"] = await self.ocr.analyze(file_path)
            detector_outputs["gradcam"] = await self.gradcam.analyze(file_path)
            detector_outputs["spectral"] = await self.spectral.analyze(file_path)
            detector_outputs["vit"] = await self.vit.analyze(file_path)
            detector_outputs["noise"] = await self.noise.analyze(file_path)
            detector_outputs["jpeg"] = await self.jpeg.analyze(file_path)

            metrics.update(
                {
                    "deepfake_face_score": detector_outputs["face"].get("deepfake_face_score", 0.0),
                    "ela_discrepancy_score": detector_outputs["ela"].get("ela_discrepancy_score", 0.0),
                    "metadata_editing_score": detector_outputs["exif"].get("metadata_editing_score", 0.0),
                    "spectral_anomaly_score": detector_outputs["spectral"].get("spectral_anomaly_score", 0.0),
                    "noise_inconsistency_score": detector_outputs["noise"].get("noise_inconsistency_score", 0.0),
                    "image_forensic_score": detector_outputs["vit"].get("calibrated_ai_score", 0.0),
                }
            )
            # Check OCR text for links / phishing
            ocr_text = detector_outputs["ocr"].get("ocr_text", "")
            if ocr_text and ("http" in ocr_text or "www." in ocr_text):
                threat_res = await ThreatIntelligenceService.check_url_or_domain(ocr_text)
                detector_outputs["threat_intel"] = threat_res
                metrics["url_threat_score"] = threat_res.get("threat_score", 0.0)

        elif asset_type == AssetType.AUDIO:
            detector_outputs["audio"] = await self.audio.analyze(file_path)
            detector_outputs["transcription"] = await self.whisper.analyze(file_path)
            metrics["audio_synthetic_score"] = detector_outputs["audio"].get("audio_synthetic_score", 0.0)
            transcript = detector_outputs["transcription"].get("transcription", "")
            if transcript:
                detector_outputs["transcript_scam"] = await self.text.analyze(transcript)
                metrics["text_scam_score"] = detector_outputs["transcript_scam"].get("text_scam_score", 0.0)

        elif asset_type == AssetType.VIDEO:
            detector_outputs["video"] = await self.video.analyze(file_path)
            detector_outputs["metadata"] = await self.exif.analyze(file_path)
            metrics["deepfake_face_score"] = detector_outputs["video"].get("temporal_deepfake_score", 0.0)

        elif asset_type == AssetType.DOCUMENT:
            detector_outputs["ocr"] = await self.ocr.analyze(file_path)
            detector_outputs["metadata"] = await self.exif.analyze(file_path)
            text = detector_outputs["ocr"].get("ocr_text", "")
            if text:
                detector_outputs["document_scam"] = await self.text.analyze(text)
                metrics["text_scam_score"] = detector_outputs["document_scam"].get("text_scam_score", 0.0)

        # Run Evidence Fusion Engine
        fusion_result = EvidenceFusionEngine.fuse_evidence(detector_outputs, metrics, strategy=fusion_strategy)
        risk_score = fusion_result["risk_score"]
        risk_level = fusion_result["risk_level"]
        confidence = fusion_result["confidence"]

        # Run Free AI Arbiter (Ollama, Hugging Face, or Zero-Cost Contextual AI Arbiter)
        from app.ai.free_ai_arbiter import FreeAIArbiter
        ai_arbiter_decision = await FreeAIArbiter.evaluate_flagging_decision(
            asset_type=asset_type.value,
            raw_metrics=metrics,
            detector_outputs=detector_outputs,
            evidence_nodes=fusion_result["evidence_nodes"],
            current_risk_score=risk_score
        )

        # Run LLM Explanation Service
        xai = LLMExplanationService.generate_explanation(
            asset_type=asset_type.value,
            risk_score=risk_score,
            risk_level=risk_level.value,
            metrics=metrics,
            detector_outputs=detector_outputs,
            threat_intel=detector_outputs.get("threat_intel")
        )

        return {
            "metrics": metrics,
            "detector_outputs": detector_outputs,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "verdict_label": fusion_result.get("verdict_label", "INCONCLUSIVE"),
            "confidence": confidence,
            "fusion_strategy": fusion_strategy,
            "evidence_nodes": fusion_result["evidence_nodes"],
            "ai_arbiter": ai_arbiter_decision,
            "xai_reasoning": xai,
        }

    async def analyze_text(self, text: str, fusion_strategy: str = "bayesian") -> Dict[str, Any]:
        text_res = await self.text.analyze(text)
        metrics = {
            "text_scam_score": text_res.get("text_scam_score", 0.0),
            "ai_text_score": text_res.get("ai_text_score", 0.0),
        }
        
        # Check if text contains URL or Phishing domain
        threat_intel = None
        if "http" in text or "www." in text:
            threat_intel = await ThreatIntelligenceService.check_url_or_domain(text)
            metrics["url_threat_score"] = threat_intel.get("threat_score", 0.0)

        detector_outputs = {"text": text_res}
        if threat_intel:
            detector_outputs["threat_intel"] = threat_intel

        fusion_result = EvidenceFusionEngine.fuse_evidence(detector_outputs, metrics, strategy=fusion_strategy)
        risk_score = fusion_result["risk_score"]
        risk_level = fusion_result["risk_level"]
        confidence = fusion_result["confidence"]

        from app.ai.free_ai_arbiter import FreeAIArbiter
        ai_arbiter_decision = await FreeAIArbiter.evaluate_flagging_decision(
            asset_type="TEXT",
            raw_metrics=metrics,
            detector_outputs=detector_outputs,
            evidence_nodes=fusion_result["evidence_nodes"],
            current_risk_score=risk_score
        )

        xai = LLMExplanationService.generate_explanation(
            asset_type="TEXT",
            risk_score=risk_score,
            risk_level=risk_level.value,
            metrics=metrics,
            detector_outputs=detector_outputs,
            threat_intel=threat_intel
        )

        return {
            "metrics": metrics,
            "detector_outputs": detector_outputs,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "verdict_label": fusion_result.get("verdict_label", "INCONCLUSIVE"),
            "confidence": confidence,
            "fusion_strategy": fusion_strategy,
            "evidence_nodes": fusion_result["evidence_nodes"],
            "ai_arbiter": ai_arbiter_decision,
            "xai_reasoning": xai,
        }

