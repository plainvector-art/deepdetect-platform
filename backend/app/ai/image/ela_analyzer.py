import os
import numpy as np
from PIL import Image, ImageChops, ImageEnhance
from app.ai.base import BaseDetector

class ELADetector(BaseDetector):
    @property
    def name(self) -> str:
        return "Error Level Analysis (ELA) Detector"

    async def analyze(self, file_path: str, quality: int = 90, scale: int = 15) -> dict:
        """
        Performs Error Level Analysis (ELA) on an image file.
        Resaves image at specified JPEG quality and compares pixel compression error difference.
        Returns ELA anomaly score between 0.0 (clean) and 1.0 (highly manipulated).
        """
        if not os.path.exists(file_path):
            return {"ela_discrepancy_score": 0.0, "error": "File not found"}

        try:
            original = Image.open(file_path).convert("RGB")
            
            # Resave to temp JPEG in memory
            temp_filename = file_path + ".ela.jpg"
            original.save(temp_filename, "JPEG", quality=quality)
            resaved = Image.open(temp_filename).convert("RGB")

            # Calculate absolute difference
            ela_image = ImageChops.difference(original, resaved)
            extrema = ela_image.getextrema()
            max_diff = max([ex[1] for ex in extrema])

            if max_diff == 0:
                max_diff = 1

            scale_factor = 255.0 / max_diff
            ela_image = ImageEnhance.Brightness(ela_image).enhance(scale_factor)

            # Convert to numpy to compute mean & variance of error intensity
            ela_np = np.array(ela_image)
            mean_error = float(np.mean(ela_np))
            std_error = float(np.std(ela_np))

            # Clean up temp file
            if os.path.exists(temp_filename):
                os.remove(temp_filename)

            # ELA Score calculation: Higher variance and mean error indicates editing artifacts
            score = round(min(1.0, (mean_error / 128.0) * 0.5 + (std_error / 64.0) * 0.5), 3)

            return {
                "ela_discrepancy_score": score,
                "mean_compression_error": round(mean_error, 2),
                "std_compression_error": round(std_error, 2)
            }
        except Exception as e:
            return {"ela_discrepancy_score": 0.0, "error": str(e)}
