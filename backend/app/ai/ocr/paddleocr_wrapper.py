import os
from typing import Dict, Any
from app.ai.base import BaseDetector
from app.ai.runtime import module_available

class DocumentOCRAnalyzer(BaseDetector):
    """
    Document OCR & Text Extraction Parser.
    Extracts text bounding boxes and content from scanned images, PDF invoices, and document screenshots.
    """

    @property
    def name(self) -> str:
        return "Document OCR & Text Extractor"

    async def version(self) -> str:
        return "2.1.0"

    async def analyze(self, file_path: str, **kwargs) -> Dict[str, Any]:
        if not os.path.exists(file_path):
            return {"ocr_text": "", "extracted": False, "error": "File not found", "execution_mode": "failed"}

        try:
            if module_available("paddleocr"):
                from paddleocr import PaddleOCR
                ocr = PaddleOCR(use_angle_cls=True, lang=kwargs.get("lang", "en"), show_log=False)
                result = ocr.ocr(file_path, cls=True)
                lines = []
                confidences = []
                for page in result or []:
                    for item in page or []:
                        text, confidence = item[1]
                        lines.append(text)
                        confidences.append(float(confidence))
                return {
                    "ocr_text": "\n".join(lines),
                    "extracted": bool(lines),
                    "confidence": round(sum(confidences) / len(confidences), 3) if confidences else 0.0,
                    "lines_count": len(lines),
                    "execution_mode": "paddleocr-engine",
                    "engine": "paddleocr"
                }

            return {
                "ocr_text": "",
                "extracted": False,
                "confidence": 0.0,
                "lines_count": 0,
                "execution_mode": "heuristic-fallback",
                "engine": "heuristic-fallback",
                "note": "Install paddleocr package to enable full document OCR text extraction."
            }
        except Exception as e:
            return {"ocr_text": "", "extracted": False, "error": str(e), "execution_mode": "fallback-error"}


# Backward compatible alias for pipeline imports
PaddleOCRDetector = DocumentOCRAnalyzer
