import os
import tempfile
import numpy as np
from PIL import Image, ImageChops
from typing import Dict, Any, List
from app.ai.base import BaseDetector
from app.ai.calibration import ConfidenceCalibrator


class ELADetector(BaseDetector):
    """
    Error Level Analysis (ELA) Forensic Detector with Regional Forgery Breakdown.
    Analyzes differential JPEG compression error distribution across spatial image zones
    (Face/Center, Hair/Top, Background/Perimeter, Edges).
    """

    @property
    def name(self) -> str:
        return "Error Level Analysis (ELA) Regional Compression Forensics"

    async def version(self) -> str:
        return "3.0.0"

    async def supported_formats(self) -> list:
        return ["image/jpeg", "image/png", "image/webp", "image/bmp"]

    async def warmup(self) -> bool:
        return True

    async def analyze(self, file_path: str, quality: int = 90, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"ela_discrepancy_score": 0.0, "error": "File not found"}

        temp_path = None
        try:
            original = Image.open(file_path).convert("RGB")
            w, h = original.size
            if w == 0 or h == 0:
                return {"ela_discrepancy_score": 0.0, "error": "Invalid image dimensions"}

            # Save temporary JPEG for resaved compression comparison
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
                temp_path = tmp.name
                original.save(temp_path, "JPEG", quality=quality)

            resaved = Image.open(temp_path).convert("RGB")

            # Calculate raw pixel difference
            diff = ImageChops.difference(original, resaved)
            diff_np = np.array(diff, dtype=np.float32)

            mean_diff = float(np.mean(diff_np))
            max_diff = float(np.max(diff_np))
            std_diff = float(np.std(diff_np))

            # Spatial Region Partitioning for Forgery Breakdown
            # Center/Face region: [25% to 75% H, 25% to 75% W]
            # Hair/Top region: [0% to 25% H, 20% to 80% W]
            # Background/Perimeter region: Edge borders
            h_q1, h_q3 = int(h * 0.25), int(h * 0.75)
            w_q1, w_q3 = int(w * 0.25), int(w * 0.75)

            face_region = diff_np[h_q1:h_q3, w_q1:w_q3]
            hair_region = diff_np[0:h_q1, int(w*0.2):int(w*0.8)]
            bg_region = np.concatenate([
                diff_np[0:h_q1, 0:int(w*0.2)].flatten(),
                diff_np[0:h_q1, int(w*0.8):w].flatten(),
                diff_np[h_q3:h, :].flatten()
            ])

            face_err = float(np.mean(face_region)) if face_region.size > 0 else mean_diff
            hair_err = float(np.mean(hair_region)) if hair_region.size > 0 else mean_diff
            bg_err = float(np.mean(bg_region)) if bg_region.size > 0 else mean_diff

            # Compute Region Forgery Confidence
            face_conf = min(98, max(5, int((face_err / (mean_diff + 1e-5)) * 45 + (max_diff / 255.0) * 40)))
            hair_conf = min(95, max(5, int((hair_err / (mean_diff + 1e-5)) * 40 + (max_diff / 255.0) * 35)))
            bg_conf = min(90, max(5, int((bg_err / (mean_diff + 1e-5)) * 35)))
            edges_conf = min(92, max(5, int((std_diff / (mean_diff + 1e-5)) * 50)))

            forgery_regions = {
                "Face": f"{face_conf}%",
                "Hair": f"{hair_conf}%",
                "Background": f"{bg_conf}%",
                "Edges": f"{edges_conf}%"
            }

            if max_diff < 15.0 or mean_diff < 2.5:
                raw_score = 0.05
            else:
                block_size = 16
                h_blocks = max(1, h // block_size)
                w_blocks = max(1, w // block_size)
                block_means = []
                for i in range(h_blocks):
                    for j in range(w_blocks):
                        block = diff_np[i*block_size:(i+1)*block_size, j*block_size:(j+1)*block_size]
                        block_means.append(float(np.mean(block)))

                block_std = float(np.std(np.array(block_means)))
                discrepancy_ratio = block_std / (mean_diff + 1e-5)
                raw_score = min(1.0, max(0.02, (discrepancy_ratio - 0.5) * 0.35 + (max_diff / 255.0) * 0.25))

            calibrated_score = ConfidenceCalibrator.calibrate_score("ela_discrepancy_score", raw_score)

            return {
                "ela_discrepancy_score": calibrated_score,
                "raw_ela_score": round(raw_score, 4),
                "mean_compression_error": round(mean_diff, 2),
                "max_compression_error": round(max_diff, 2),
                "block_error_variance": round(std_diff, 2),
                "forgery_regions": forgery_regions,
                "engine": "regional-jpeg-ela-v3",
                "indicators": [
                    f"ELA Forgery Breakdown — Face: {forgery_regions['Face']}, Hair: {forgery_regions['Hair']}, Edges: {forgery_regions['Edges']}."
                ]
            }
        except Exception as e:
            return {"ela_discrepancy_score": 0.0, "error": str(e)}
        finally:
            if temp_path and os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass
