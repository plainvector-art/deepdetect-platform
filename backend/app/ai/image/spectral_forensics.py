import os
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image, ImageFilter

from app.ai.base import BaseDetector


class SpectralForensicsDetector(BaseDetector):
    """Specula-inspired FFT and sensor-noise analysis for AI image artifacts."""

    @property
    def name(self) -> str:
        return "Specula Frequency & Noise Forensics"

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"spectral_anomaly_score": 0.0, "noise_inconsistency_score": 0.0, "error": "File not found"}

        try:
            image = Image.open(file_path).convert("RGB")
            gray = np.array(image.convert("L"), dtype=np.float32)
            spectral_score, spectral_evidence, radial_profile = self._frequency_score(gray)
            noise_score, noise_stats = self._noise_score(image)
            combined = round((spectral_score * 0.55) + (noise_score * 0.45), 3)

            indicators = []
            if spectral_score >= 0.55:
                indicators.append("Frequency-domain spectrum shows synthetic-media artifacts.")
            if noise_score >= 0.55:
                indicators.append("Sensor-noise residuals vary sharply across image regions.")

            return {
                "spectral_anomaly_score": spectral_score,
                "noise_inconsistency_score": noise_score,
                "image_forensic_score": combined,
                "frequency_evidence": spectral_evidence,
                "noise_stats": noise_stats,
                "radial_profile": radial_profile,
                "indicators": indicators,
                "engine": "specula-inspired-fft-noise",
            }
        except Exception as exc:
            return {"spectral_anomaly_score": 0.0, "noise_inconsistency_score": 0.0, "error": str(exc)}

    def _frequency_score(self, gray: np.ndarray) -> Tuple[float, List[str], List[dict]]:
        shifted = np.fft.fftshift(np.fft.fft2(gray))
        magnitude = np.abs(shifted)
        profile = self._radial_profile(magnitude)
        evidence: List[str] = []
        scores: List[float] = []

        if len(profile) > 10:
            low = float(np.sum(profile[: len(profile) // 4]))
            high = float(np.sum(profile[len(profile) // 4 :]))
            total = low + high
            hf_ratio = high / total if total else 0.0
            if hf_ratio < 0.15:
                evidence.append("Very low high-frequency energy suggests over-smoothed synthetic content.")
                scores.append(0.72)
            elif hf_ratio > 0.85:
                evidence.append("Very high high-frequency energy suggests sharpening or generation artifacts.")
                scores.append(0.58)
            else:
                scores.append(max(0.05, abs(hf_ratio - 0.48)))

            profile_norm = profile / (np.max(profile) + 1e-9)
            high_band = profile_norm[len(profile_norm) // 3 :]
            if len(high_band) > 6:
                peaks = int(np.sum((high_band[1:-1] > high_band[:-2]) & (high_band[1:-1] > high_band[2:]) & (high_band[1:-1] > 0.25)))
                if peaks > 3:
                    evidence.append(f"Detected {peaks} repeated high-frequency peaks, a checkerboard-like GAN signature.")
                    scores.append(min(1.0, 0.15 * peaks))

            decay = np.diff(profile[1 : max(2, len(profile) // 2)])
            if len(decay) and float(np.std(decay) / (np.mean(np.abs(decay)) + 1e-9)) < 0.5:
                evidence.append("Spectral decay is unusually smooth for a natural photograph.")
                scores.append(0.42)

        sampled = profile / (np.max(profile) + 1e-9) if len(profile) else np.array([])
        step = max(1, len(sampled) // 32) if len(sampled) else 1
        radial_profile = [
            {"frequency": int(idx), "power": round(float(sampled[idx]), 4)}
            for idx in range(0, len(sampled), step)
        ][:32]

        return round(float(np.mean(scores)) if scores else 0.1, 3), evidence or ["Frequency spectrum follows expected natural-image decay."], radial_profile

    def _noise_score(self, image: Image.Image) -> Tuple[float, Dict[str, float]]:
        original = np.array(image, dtype=np.float32)
        denoised = np.array(image.filter(ImageFilter.MedianFilter(size=5)), dtype=np.float32)
        residual = original - denoised

        block_size = 64
        h, w = residual.shape[:2]
        variances = []
        for y in range(0, max(h - block_size + 1, 1), block_size):
            for x in range(0, max(w - block_size + 1, 1), block_size):
                block = residual[y : min(y + block_size, h), x : min(x + block_size, w)]
                variances.append(float(np.var(block)))

        if len(variances) < 4:
            return 0.1, {"blocks_analyzed": float(len(variances)), "coefficient_of_variation": 0.0}

        flat = np.array(variances)
        mean_var = float(np.mean(flat))
        cv = float(np.std(flat) / (mean_var + 1e-9))
        q1, q3 = np.percentile(flat, [25, 75])
        iqr = q3 - q1
        outlier_ratio = float(np.mean((flat < q1 - 1.5 * iqr) | (flat > q3 + 1.5 * iqr)))
        score = min(1.0, (cv / 2.0) * 0.6 + (outlier_ratio * 5.0) * 0.4)
        return round(score, 3), {
            "blocks_analyzed": float(len(flat)),
            "mean_variance": round(mean_var, 2),
            "coefficient_of_variation": round(cv, 3),
            "outlier_ratio": round(outlier_ratio, 3),
        }

    def _radial_profile(self, magnitude: np.ndarray) -> np.ndarray:
        h, w = magnitude.shape
        cy, cx = h // 2, w // 2
        y, x = np.ogrid[:h, :w]
        radius = np.sqrt((x - cx) ** 2 + (y - cy) ** 2).astype(int)
        max_radius = min(cy, cx)
        profile = np.zeros(max_radius)
        for idx in range(max_radius):
            mask = radius == idx
            if np.any(mask):
                profile[idx] = np.mean(magnitude[mask])
        return profile
