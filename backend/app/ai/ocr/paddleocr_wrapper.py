import os
from app.ai.base import BaseDetector
from app.ai.runtime import module_available

class PaddleOCRDetector(BaseDetector):
    """
    PaddleOCR Text & Document OCR Parser.
    Extracts text bounding boxes and content from scanned images, PDF invoices, and document screenshots.
    """

    @property
    def name(self) -> str:
        return "PaddleOCR Document & Image Text Extractor"

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"ocr_text": "", "extracted": False, "error": "File not found"}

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
                    "engine": "paddleocr",
                }

            return {
                "ocr_text": "",
                "extracted": False,
                "confidence": 0.0,
                "lines_count": 0,
                "engine": "heuristic-fallback",
                "note": "Install paddleocr to enable full document OCR."
            }
        except Exception as e:
            return {"ocr_text": "", "extracted": False, "error": str(e)}
