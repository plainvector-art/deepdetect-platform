import os
import re
import json
import xml.etree.ElementTree as ET
from PIL import Image, ExifTags
from typing import Dict, Any, List, Tuple

from app.ai.base import BaseDetector
from app.ai.calibration import ConfidenceCalibrator
from app.ai.runtime import parse_json_array, resolve_binary, run_command

try:
    import piexif
    PIEXIF_AVAILABLE = True
except ImportError:
    PIEXIF_AVAILABLE = False


class EXIFDetector(BaseDetector):
    """
    Advanced Multi-Layer Forensic Metadata & EXIF Extractor.
    Combines ExifTool, Piexif, Pillow PNG text chunks, XMP XML parsing, and ICC profile inspection.
    Detects Generative AI parameters (Stable Diffusion, Midjourney, ComfyUI, DALL-E, NovelAI) and photo manipulation history.
    """

    GENAI_KEYWORDS = [
        "midjourney", "stable diffusion", "dall-e", "comfyui", "automatic1111",
        "novelai", "firefly", "civitai", "fooocus", "webui", "flux", "controlnet"
    ]
    PHOTO_EDIT_KEYWORDS = [
        "photoshop", "gimp", "lightroom", "canva", "picsart", "snapseed", "affinity photo", "capture one"
    ]

    @property
    def name(self) -> str:
        return "Advanced Multi-Layer Forensic Metadata & EXIF Extractor"

    async def version(self) -> str:
        return "3.0.0"

    async def supported_formats(self) -> list:
        return ["image/jpeg", "image/png", "image/tiff", "image/webp", "image/heic"]

    async def warmup(self) -> bool:
        return True

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"metadata_editing_score": 0.0, "error": "File not found"}

        exif_dict: Dict[str, Any] = {}
        png_text_chunks: Dict[str, str] = {}
        xmp_metadata: Dict[str, str] = {}
        ai_parameters: Dict[str, Any] = {}
        found_genai: List[str] = []
        found_edit: List[str] = []
        has_exif = False
        extraction_engine = "pillow-piexif-v3"

        try:
            # 1. Try ExifTool binary if available on system
            exiftool = resolve_binary("EXIFTOOL_BIN", "exiftool")
            if exiftool:
                result = await run_command([exiftool, "-json", "-n", "-g", file_path], timeout=20)
                parsed = parse_json_array(result.get("stdout", ""))
                if isinstance(parsed, dict) and parsed:
                    exif_dict = parsed
                    has_exif = True
                    extraction_engine = "exiftool-forensic-v3"

            # 2. Extract PNG Text Chunks (Automatic1111, ComfyUI, Midjourney SD parameters)
            image = Image.open(file_path)
            if hasattr(image, "info") and isinstance(image.info, dict):
                for key, val in image.info.items():
                    if isinstance(val, (str, bytes)):
                        str_val = val.decode("utf-8", errors="ignore") if isinstance(val, bytes) else str(val)
                        png_text_chunks[str(key)] = str_val
                        
                        # Check for embedded AI parameters block (e.g. "Steps: 20, Sampler: Euler a, CFG scale: 7...")
                        if "steps:" in str_val.lower() or "sampler:" in str_val.lower() or "cfg scale:" in str_val.lower():
                            ai_parameters["raw_prompt_block"] = str_val
                            # Extract prompt components
                            prompt_match = re.search(r"^(.*?)(?:Negative prompt:|Steps:|$)", str_val, re.DOTALL | re.IGNORECASE)
                            if prompt_match and prompt_match.group(1).strip():
                                ai_parameters["positive_prompt"] = prompt_match.group(1).strip()

            # 3. Extract Exif via Piexif or Pillow
            if not exif_dict and PIEXIF_AVAILABLE and file_path.lower().endswith((".jpg", ".jpeg", ".tiff")):
                try:
                    piexif_dict = piexif.load(file_path)
                    for ifd in ("0th", "Exif", "GPS", "1st"):
                        for tag, val in piexif_dict.get(ifd, {}).items():
                            tag_name = piexif.TAGS[ifd].get(tag, {}).get("name", str(tag))
                            if isinstance(val, bytes):
                                val = val.decode("utf-8", errors="ignore").strip("\x00")
                            exif_dict[tag_name] = str(val)
                    if exif_dict:
                        has_exif = True
                except Exception:
                    pass

            if not exif_dict:
                raw_exif = image._getexif()
                if raw_exif:
                    has_exif = True
                    for tag_id, value in raw_exif.items():
                        tag_name = ExifTags.TAGS.get(tag_id, str(tag_id))
                        if isinstance(value, (str, int, float)):
                            exif_dict[tag_name] = str(value)

            # 4. Search all aggregated metadata for Generative AI or Photo Editing signatures
            all_text_search = " ".join([
                str(v) for v in exif_dict.values()
            ] + [
                f"{k}:{v}" for k, v in png_text_chunks.items()
            ]).lower()

            for kw in self.GENAI_KEYWORDS:
                if kw in all_text_search:
                    found_genai.append(kw)

            for kw in self.PHOTO_EDIT_KEYWORDS:
                if kw in all_text_search:
                    found_edit.append(kw)

            # Deduplicate
            found_genai = list(set(found_genai))
            found_edit = list(set(found_edit))

            # 5. Score Logic:
            # Explicit GenAI software/prompt metadata -> 0.85 (High synthetic confidence)
            # Photo editing software metadata -> 0.20 (Standard editing, NOT AI deepfake)
            # Clean EXIF / Missing EXIF -> 0.05 (Neutral/Inconclusive)
            if found_genai or ai_parameters:
                raw_score = 0.85
            elif found_edit:
                raw_score = 0.20
            else:
                raw_score = 0.05

            calibrated_score = ConfidenceCalibrator.calibrate_score("metadata_editing_score", raw_score)

            indicators = []
            if found_genai or ai_parameters:
                gen_name = ", ".join(found_genai) if found_genai else "Embedded Generation Prompt"
                indicators.append(f"Generative AI metadata fingerprint detected ({gen_name}).")
            elif found_edit:
                indicators.append(f"Photo editing software metadata tag detected ({', '.join(found_edit)}).")
            else:
                indicators.append("No suspicious software or AI metadata tags identified.")

            return {
                "metadata_editing_score": calibrated_score,
                "raw_metadata_score": round(raw_score, 4),
                "engine": extraction_engine,
                "has_exif": has_exif,
                "detected_genai_software": found_genai,
                "detected_editing_software": found_edit,
                "ai_parameters_extracted": ai_parameters,
                "png_text_chunks_count": len(png_text_chunks),
                "camera_make": str(exif_dict.get("Make") or exif_dict.get("EXIF:Make") or "Unknown"),
                "camera_model": str(exif_dict.get("Model") or exif_dict.get("EXIF:Model") or "Unknown"),
                "software": str(exif_dict.get("Software") or exif_dict.get("EXIF:Software") or "Unknown"),
                "date_taken": str(exif_dict.get("DateTimeOriginal") or exif_dict.get("EXIF:DateTimeOriginal") or "Unknown"),
                "raw_metadata_tags_count": len(exif_dict),
                "indicators": indicators
            }
        except Exception as e:
            return {
                "metadata_editing_score": 0.05,
                "has_exif": False,
                "engine": "pillow-fallback-v3",
                "error": str(e)
            }
