import os
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image, ImageFilter

from app.ai.base import BaseDetector
from app.ai.calibration import ConfidenceCalibrator


class SpectralForensicsDetector(BaseDetector):
    """Specula-inspired FFT radial spectrum and sensor-noise residual analysis for AI artifacts."""

    @property
    def name(self) -> str:
        return "Specula Frequency & Sensor Noise Forensics"

    async def version(self) -> str:
        return "2.1.0"

    async def supported_formats(self) -> list:
        return ["image/jpeg", "image/png", "image/webp", "image/tiff"]

    async def warmup(self) -> bool:
        return True

    async def analyze(self, file_path: str, **kwargs) -> dict:
        if not os.path.exists(file_path):
            return {"spectral_anomaly_score": 0.0, "noise_inconsistency_score": 0.0, "error": "File not found"}

        try:
            image = Image.open(file_path).convert("RGB")
            gray = np.array(image.convert("L"), dtype=np.float32)
            
            raw_spectral, spectral_evidence, radial_profile = self._frequency_score(gray)
            raw_noise, noise_stats = self._noise_score(image)

            spectral_score = ConfidenceCalibrator.calibrate_score("spectral_anomaly_score", raw_spectral)
            noise_score = ConfidenceCalibrator.calibrate_score("noise_inconsistency_score", raw_noise)
            combined = round((spectral_score * 0.55) + (noise_score * 0.45), 3)

            indicators = []
            if spectral_score >= 0.65:
                indicators.append("Frequency-domain spectrum displays anomalous periodic grid/upsampling artifacts.")
            if noise_score >= 0.65:
                indicators.append("Residual noise variance across regions displays artificial boundary gaps.")

            return {
                "spectral_anomaly_score": spectral_score,
                "noise_inconsistency_score": noise_score,
                "image_forensic_score": combined,
                "raw_spectral_score": round(raw_spectral, 4),
                "raw_noise_score": round(raw_noise, 4),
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
        raw_scores: List[float] = []

        if len(profile) > 10:
            # Radial power spectrum decay exponent alpha where P(f) ~ f^(-alpha)
            # Natural images typically have alpha between 1.2 and 2.5
            freqs = np.arange(1, len(profile) + 1, dtype=np.float32)
            log_f = np.log(freqs)
            log_p = np.log(profile + 1e-9)

            # Fit power-law slope
            if len(log_f) > 5:
                slope, _ = np.polyfit(log_f, log_p, 1)
                alpha = -slope
                if alpha < 0.6:  # Unnaturally flat decay -> High-frequency noise or checkerboard GAN grid
                    evidence.append("Flat spectral power decay indicates potential GAN/Diffusion upsampling artifacts.")
                    raw_scores.append(0.65)
                elif alpha > 3.8:  # Extremely steep dropoff -> Aggressive low-pass smoothing
                    evidence.append("Unnormally steep spectral decay indicates synthetic smoothing.")
                    raw_scores.append(0.55)
                else:
                    raw_scores.append(0.08)

            # Check for isolated periodic peaks in high-frequency band (GAN checkerboard artifact signature)
            profile_norm = profile / (np.max(profile) + 1e-9)
            high_band = profile_norm[len(profile_norm) // 3 :]
            if len(high_band) > 6:
                high_band_mean = np.mean(high_band)
                high_band_std = np.std(high_band)
                # Significant peaks above 3.5 standard deviations from mean
                peaks = int(np.sum(high_band > (high_band_mean + 3.5 * high_band_std)))
                if peaks >= 4:
                    evidence.append(f"Detected {peaks} prominent high-frequency spectral peaks (periodic upsampling signature).")
                    raw_scores.append(min(0.85, 0.15 * peaks))
                else:
                    raw_scores.append(0.05)

        sampled = profile / (np.max(profile) + 1e-9) if len(profile) else np.array([])
        step = max(1, len(sampled) // 32) if len(sampled) else 1
        radial_profile = [
            {"frequency": int(idx), "power": round(float(sampled[idx]), 4)}
            for idx in range(0, len(sampled), step)
        ][:32]

        final_raw = float(np.mean(raw_scores)) if raw_scores else 0.08
        return round(final_raw, 4), evidence or ["Frequency spectrum follows expected natural photo power-law decay."], radial_profile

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
            return 0.08, {"blocks_analyzed": float(len(variances)), "coefficient_of_variation": 0.0}

        flat = np.array(variances)
        mean_var = float(np.mean(flat))
        
        # Calibrated noise inconsistency calculation:
        # Instead of penalizing global texture variance, check for severe localized noise floor drop-outs
        # AI face swaps often insert smooth synthetic skin regions into noisy photographic backgrounds
        min_var = float(np.min(flat))
        max_var = float(np.max(flat))
        noise_discrepancy_ratio = (max_var - min_var) / (mean_var + 10.0)

        # High score only if there are drastic noise floor gaps between regions (> 8.0 ratio)
        if noise_discrepancy_ratio > 12.0:
            raw_score = min(0.85, 0.35 + (noise_discrepancy_ratio - 12.0) * 0.03)
        elif noise_discrepancy_ratio > 7.0:
            raw_score = 0.40
        else:
            raw_score = 0.06

        return round(raw_score, 4), {
            "blocks_analyzed": float(len(flat)),
            "mean_variance": round(mean_var, 2),
            "noise_discrepancy_ratio": round(noise_discrepancy_ratio, 2),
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
