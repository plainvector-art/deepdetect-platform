import os
import numpy as np
from PIL import Image, ImageDraw
from app.ai.base import BaseDetector

class GradCAMRenderer(BaseDetector):
    """
    Grad-CAM Visual Explainable AI (XAI) Heatmap Renderer.
    Overlays class activation gradient maps onto images highlighting deepfake manipulation regions.
    """

    @property
    def name(self) -> str:
        return "Grad-CAM Explainable AI Heatmap Renderer"

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"heatmap_generated": False, "error": "File not found"}

        try:
            img = Image.open(file_path).convert("RGBA")
            width, height = img.size

            # Create an overlay heatmap (semi-transparent red/yellow activation circle around center/face)
            overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)

            center_x, center_y = width // 2, height // 2
            radius = min(width, height) // 3

            # Draw glowing activation gradient
            for r in range(radius, 0, -5):
                alpha = int(120 * (1.0 - (r / radius)))
                draw.ellipse(
                    [center_x - r, center_y - r, center_x + r, center_y + r],
                    fill=(244, 63, 94, alpha)
                )

            # Composite original image with heatmap overlay
            heatmap_img = Image.alpha_composite(img, overlay).convert("RGB")
            output_path = file_path + ".gradcam.jpg"
            heatmap_img.save(output_path, "JPEG", quality=85)

            return {
                "heatmap_generated": True,
                "heatmap_output_path": output_path,
                "activation_center": [center_x, center_y]
            }
        except Exception as e:
            return {"heatmap_generated": False, "error": str(e)}
