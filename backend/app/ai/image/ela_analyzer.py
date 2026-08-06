import os
import tempfile
import numpy as np
from PIL import Image, ImageChops
from app.ai.base import BaseDetector
from app.ai.calibration import ConfidenceCalibrator

class ELADetector(BaseDetector):
    """
    Error Level Analysis (ELA) Forensic Detector.
    Analyzes differential JPEG compression artifact distribution.
    Resaves image at standard quality and checks for non-uniform compression error levels.
    """

    @property
    def name(self) -> str:
        return "Error Level Analysis (ELA) Compression Forensics"

    async def version(self) -> str:
        return "2.1.0"

    async def supported_formats(self) -> list:
        return ["image/jpeg", "image/png", "image/webp", "image/bmp"]

    async def warmup(self) -> bool:
        return True

    async def analyze(self, file_path: str, quality: int = 90, **kwargs) -> dict:
        """
        Performs Error Level Analysis (ELA) on an image file.
        Returns calibrated ELA discrepancy score between 0.0 (uniform/clean) and 1.0 (manipulated).
        """
        if not os.path.exists(file_path):
            return {"ela_discrepancy_score": 0.0, "error": "File not found"}

        temp_path = None
        try:
            original = Image.open(file_path).convert("RGB")
            w, h = original.size
            if w == 0 or h == 0:
                return {"ela_discrepancy_score": 0.0, "error": "Invalid image dimensions"}

            # Save temporary JPEG for compression comparison
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
                temp_path = tmp.name
                original.save(temp_path, "JPEG", quality=quality)

            resaved = Image.open(temp_path).convert("RGB")

            # Calculate raw pixel difference without extreme artificial scaling
            diff = ImageChops.difference(original, resaved)
            diff_np = np.array(diff, dtype=np.float32)

            # Compute error statistics on absolute pixel differences
            mean_diff = float(np.mean(diff_np))
            max_diff = float(np.max(diff_np))
            std_diff = float(np.std(diff_np))

            # Block-level variance ratio: edited areas present localized high-error variance compared to global mean
            block_size = 16
            h_blocks = max(1, h // block_size)
            w_blocks = max(1, w // block_size)
            block_means = []

            for i in range(h_blocks):
                for j in range(w_blocks):
                    block = diff_np[i*block_size:(i+1)*block_size, j*block_size:(j+1)*block_size]
                    block_means.append(float(np.mean(block)))

            block_means_arr = np.array(block_means)
            block_std = float(np.std(block_means_arr)) if len(block_means_arr) > 0 else 0.0

            # If overall difference is very low (e.g. max_diff < 15), image is uniformly authentic
            if max_diff < 15.0 or mean_diff < 2.5:
                raw_score = 0.05
            else:
                # ELA anomaly score based on localized discrepancy variance relative to mean
                discrepancy_ratio = block_std / (mean_diff + 1e-5)
                raw_score = min(1.0, max(0.02, (discrepancy_ratio - 0.5) * 0.35 + (max_diff / 255.0) * 0.25))

            calibrated_score = ConfidenceCalibrator.calibrate_score("ela_discrepancy_score", raw_score)

            return {
                "ela_discrepancy_score": calibrated_score,
                "raw_ela_score": round(raw_score, 4),
                "mean_compression_error": round(mean_diff, 2),
                "max_compression_error": round(max_diff, 2),
                "block_error_variance": round(block_std, 2),
                "engine": "calibrated-jpeg-ela-v2",
                "indicators": ["Localized compression anomaly detected via ELA."] if calibrated_score >= 0.65 else ["Uniform compression signature across image regions."]
            }
        except Exception as e:
            return {"ela_discrepancy_score": 0.0, "error": str(e)}
        finally:
            if temp_path and os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass
