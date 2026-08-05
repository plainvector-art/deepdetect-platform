import asyncio
from pathlib import Path

from PIL import Image

from app.ai.image.spectral_forensics import SpectralForensicsDetector
from app.services.detector_manifest import DetectorManifestService


def test_spectral_forensics_detector_returns_metrics(tmp_path: Path):
    image_path = tmp_path / "forensic_sample.png"
    Image.new("RGB", (160, 160), color=(32, 96, 144)).save(image_path)

    detector = SpectralForensicsDetector()
    result = asyncio.run(detector.analyze(str(image_path)))

    assert "spectral_anomaly_score" in result
    assert "noise_inconsistency_score" in result
    assert "image_forensic_score" in result
    assert result["engine"] == "specula-inspired-fft-noise"


def test_detector_manifest_reports_capabilities():
    manifest = DetectorManifestService.capability_matrix()

    assert manifest["ensemble_method"] == "weighted-risk-voting"
    assert any(detector["id"] == "specula_fft_noise" for detector in manifest["detectors"])
    assert any(detector["id"] == "deepdetect_risk_ensemble" for detector in manifest["detectors"])
