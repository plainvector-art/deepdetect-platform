import os
from app.ai.base import BaseDetector
from app.ai.runtime import module_available

class WhisperTranscriber(BaseDetector):
    """
    OpenAI Whisper Speech-to-Text Transcription Engine.
    Converts voice recordings into text streams for downstream scam evaluation.
    """

    @property
    def name(self) -> str:
        return "OpenAI Whisper Speech-to-Text Engine"

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"transcription": "", "error": "File not found"}

        try:
            if module_available("whisper"):
                import whisper

                model_name = kwargs.get("model_name", os.getenv("WHISPER_MODEL", "base"))
                model = whisper.load_model(model_name)
                result = model.transcribe(file_path)
                return {
                    "transcription": result.get("text", "").strip(),
                    "language_detected": result.get("language", "unknown"),
                    "confidence": 0.90,
                    "engine": f"whisper-{model_name}",
                }

            mock_transcription = ""
            return {
                "transcription": mock_transcription,
                "language_detected": "unknown",
                "confidence": 0.0,
                "engine": "fallback",
                "note": "Install openai-whisper to enable speech-to-text transcription."
            }
        except Exception as e:
            return {"transcription": "", "error": str(e)}
