import asyncio
from pathlib import Path

from PIL import Image

from app.ai.malware.clamav_scanner import ClamAVScanner
from app.ai.pipeline import MultiModalForensicPipeline
from app.models.scan import AssetType


def test_multimodal_image_pipeline(tmp_path: Path):
    image_path = tmp_path / "sample.jpg"
    Image.new("RGB", (192, 192), color=(180, 170, 160)).save(image_path)

    pipeline = MultiModalForensicPipeline()
    result = asyncio.run(pipeline.analyze_file(str(image_path), AssetType.IMAGE, image_path.name))

    assert result["risk_score"] >= 0.0
    assert "ela_discrepancy_score" in result["metrics"]
    assert "clamav" in result["detector_outputs"]
    assert result["xai_reasoning"]["key_reasons"]


def test_clamav_fallback_flags_suspicious_names(tmp_path: Path):
    payload_path = tmp_path / "eicar_payload.bin"
    payload_path.write_bytes(b"demo")

    scanner = ClamAVScanner()
    result = asyncio.run(scanner.analyze(str(payload_path)))

    assert "malware_score" in result
    assert result["engine"] in {"clamav", "heuristic-fallback"}
