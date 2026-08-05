from typing import Any, Dict, List

from app.ai.runtime import module_available, resolve_binary


class DetectorManifestService:
    """DeepSafe-inspired detector registry for demo health and capability reporting."""

    DETECTORS = [
        {"id": "clamav", "modality": "file", "optional": True, "binary": ("CLAMSCAN_BIN", "clamscan")},
        {"id": "exiftool", "modality": "metadata", "optional": True, "binary": ("EXIFTOOL_BIN", "exiftool")},
        {"id": "paddleocr", "modality": "document", "optional": True, "module": "paddleocr"},
        {"id": "whisper", "modality": "audio", "optional": True, "module": "whisper"},
        {"id": "insightface", "modality": "image", "optional": True, "module": "insightface"},
        {"id": "opencv", "modality": "video", "optional": False, "module": "cv2"},
        {"id": "specula_fft_noise", "modality": "image", "optional": False},
        {"id": "defakepy_text_heuristics", "modality": "text", "optional": False},
        {"id": "deepdetect_risk_ensemble", "modality": "all", "optional": False},
    ]

    @classmethod
    def capability_matrix(cls) -> Dict[str, Any]:
        detectors: List[Dict[str, Any]] = []
        for detector in cls.DETECTORS:
            available = True
            detail = "built-in"
            if "module" in detector:
                available = module_available(detector["module"])
                detail = f"python module: {detector['module']}"
            if "binary" in detector:
                env_var, binary = detector["binary"]
                path = resolve_binary(env_var, binary)
                available = path is not None
                detail = path or f"set {env_var} or add {binary} to PATH"
            detectors.append({**detector, "available": available, "detail": detail})

        return {
            "status": "degraded" if any(not d["available"] and not d["optional"] for d in detectors) else "ready",
            "ensemble_method": "weighted-risk-voting",
            "detectors": detectors,
        }
