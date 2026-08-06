import os
import tempfile
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from pydantic import BaseModel

from app.services.model_registry import ModelRegistryService
from app.ai.image.deepfake_face_detector import FacialForensicsDetector
from app.ai.image.ela_analyzer import ELADetector
from app.ai.image.spectral_forensics import SpectralForensicsDetector
from app.ai.audio.speechbrain_wrapper import AudioSpectralSyntheticsDetector
from app.ai.video.temporal_analyzer import TemporalVideoAnalyzer
from app.ai.text.scam_classifier import KeywordPatternScamClassifier

router = APIRouter()

# Instantiate standalone models
face_detector = FacialForensicsDetector()
ela_detector = ELADetector()
spectral_detector = SpectralForensicsDetector()
audio_detector = AudioSpectralSyntheticsDetector()
temporal_detector = TemporalVideoAnalyzer()
text_classifier = KeywordPatternScamClassifier()



class ModelPredictTextRequest(BaseModel):
    text: str


@router.get("", response_model=List[Dict[str, Any]])
async def list_models():
    """Retrieve catalog of all integrated AI detection models with performance metadata."""
    return ModelRegistryService.get_registered_models()


@router.get("/{model_id}", response_model=Dict[str, Any])
async def get_model_details(model_id: str):
    """Retrieve metadata, training dataset, and limitations for a specific model."""
    details = ModelRegistryService.get_model_details(model_id)
    if "error" in details:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' not found in registry")
    return details


@router.post("/{model_id}/predict")
async def predict_standalone_model(
    model_id: str,
    file: Optional[UploadFile] = File(None),
    text_input: Optional[str] = None
):
    """Run an individual AI model on its own on a given asset."""
    model_info = ModelRegistryService.get_model_details(model_id)
    if "error" in model_info:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' not found")

    temp_path = None
    if file:
        file_bytes = await file.read()
        ext = os.path.splitext(file.filename)[1] or ".bin"
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as temp_file:
            temp_file.write(file_bytes)
            temp_path = temp_file.name

    try:
        if model_id == "insightface_deepfakebench":
            if not temp_path:
                raise HTTPException(status_code=400, detail="Image file required for face detector")
            res = await face_detector.analyze(temp_path)
        elif model_id == "ela_forensics":
            if not temp_path:
                raise HTTPException(status_code=400, detail="Image file required for ELA detector")
            res = await ela_detector.analyze(temp_path)
        elif model_id == "specula_spectral":
            if not temp_path:
                raise HTTPException(status_code=400, detail="Image file required for Spectral detector")
            res = await spectral_detector.analyze(temp_path)
        elif model_id == "speechbrain_antispoof":
            if not temp_path:
                raise HTTPException(status_code=400, detail="Audio file required for SpeechBrain detector")
            res = await audio_detector.analyze(temp_path)
        elif model_id == "temporal_analyzer":
            if not temp_path:
                raise HTTPException(status_code=400, detail="Video file required for Temporal detector")
            res = await temporal_detector.analyze(temp_path)
        elif model_id == "deberta_scam_classifier":
            txt = text_input or (file_bytes.decode("utf-8", errors="ignore") if file else "")
            if not txt:
                raise HTTPException(status_code=400, detail="Text input or text file required for DeBERTa classifier")
            res = await text_classifier.analyze(txt)
        else:
            raise HTTPException(status_code=400, detail=f"Model '{model_id}' does not support direct execution")

        raw_score = next((v for k, v in res.items() if k.endswith("_score")), 0.5)
        verdict = "AI GENERATED / FAKE" if raw_score >= 0.50 else "AUTHENTIC / REAL"

        return {
            "model_id": model_id,
            "model_name": model_info.get("name"),
            "modality": model_info.get("modality"),
            "version": model_info.get("version"),
            "standalone_prediction": res,
            "raw_score": raw_score,
            "verdict": verdict,
            "confidence": round(min(0.99, max(0.50, 0.50 + abs(raw_score - 0.50))), 2)
        }
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
