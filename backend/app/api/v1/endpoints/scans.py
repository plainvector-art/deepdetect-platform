import os
import hashlib
import tempfile
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.core.database import get_db
from app.models.scan import Scan, AssetType, ScanStatus
from app.models.forensic import ForensicDetail
from app.schemas.scan import ScanDetailResponse, ScanCreateResponse, TextScanRequest, UrlScanRequest, XaiReasoning

from app.ai.pipeline import MultiModalForensicPipeline
from app.ai.network.url_scanner import URLScanner
from app.services.risk_aggregator import RiskAggregator
from app.services.threat_service import ThreatIntelService

router = APIRouter()

forensic_pipeline = MultiModalForensicPipeline()
url_scanner = URLScanner()

@router.post("/upload", response_model=ScanDetailResponse)
async def upload_asset(
    file: UploadFile = File(...),
    asset_type: AssetType = Form(AssetType.IMAGE),
    db: AsyncSession = Depends(get_db)
):
    file_bytes = await file.read()
    file_sha256 = hashlib.sha256(file_bytes).hexdigest()
    file_size = len(file_bytes)

    # Check deduplication
    result = await db.execute(select(Scan).where(Scan.file_sha256 == file_sha256))
    existing_scan = result.scalars().first()
    if existing_scan and existing_scan.status == ScanStatus.COMPLETED:
        f_result = await db.execute(select(ForensicDetail).where(ForensicDetail.scan_id == existing_scan.id))
        forensic = f_result.scalars().first()
        xai = XaiReasoning(
            summary=forensic.xai_reasoning.get("summary", ""),
            key_reasons=forensic.xai_reasoning.get("key_reasons", [])
        ) if forensic and forensic.xai_reasoning else None

        return ScanDetailResponse(
            scan_id=existing_scan.id,
            asset_type=existing_scan.asset_type,
            file_name=existing_scan.file_name,
            file_sha256=existing_scan.file_sha256,
            file_size_bytes=existing_scan.file_size_bytes,
            mime_type=existing_scan.mime_type,
            status=existing_scan.status,
            risk_score=existing_scan.risk_score,
            risk_level=existing_scan.risk_level,
            confidence=existing_scan.confidence,
            xai_reasoning=xai,
            aggregated_metrics=existing_scan.aggregated_metrics,
            created_at=existing_scan.created_at,
            completed_at=existing_scan.completed_at
        )

    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
        temp_file.write(file_bytes)
        temp_path = temp_file.name

    try:
        analysis = await forensic_pipeline.analyze_file(temp_path, asset_type, file.filename)
        aggregated_metrics = analysis["metrics"]
        xai_summary = analysis["xai_reasoning"]["summary"]
        key_reasons = analysis["xai_reasoning"]["key_reasons"]

        scan_record = Scan(
            asset_type=asset_type,
            file_name=file.filename,
            file_sha256=file_sha256,
            file_size_bytes=file_size,
            mime_type=file.content_type,
            status=ScanStatus.COMPLETED,
            risk_score=analysis["risk_score"],
            risk_level=analysis["risk_level"],
            confidence=analysis["confidence"],
            aggregated_metrics=aggregated_metrics,
            completed_at=datetime.now(timezone.utc)
        )
        db.add(scan_record)
        await db.commit()
        await db.refresh(scan_record)

        forensic_record = ForensicDetail(
            scan_id=scan_record.id,
            deepfake_metrics=analysis["detector_outputs"].get("face") or analysis["detector_outputs"].get("video"),
            ocr_extracted_text=analysis["detector_outputs"].get("ocr"),
            audio_analysis=analysis["detector_outputs"].get("audio") or analysis["detector_outputs"].get("transcription"),
            text_scam_analysis=analysis["detector_outputs"].get("transcript_scam") or analysis["detector_outputs"].get("document_scam"),
            metadata_exif=analysis["detector_outputs"].get("exif") or analysis["detector_outputs"].get("metadata"),
            xai_reasoning={"summary": xai_summary, "key_reasons": key_reasons}
        )
        db.add(forensic_record)
        await db.commit()

        xai = XaiReasoning(summary=xai_summary, key_reasons=key_reasons)

        return ScanDetailResponse(
            scan_id=scan_record.id,
            asset_type=scan_record.asset_type,
            file_name=scan_record.file_name,
            file_sha256=scan_record.file_sha256,
            file_size_bytes=scan_record.file_size_bytes,
            mime_type=scan_record.mime_type,
            status=scan_record.status,
            risk_score=scan_record.risk_score,
            risk_level=scan_record.risk_level,
            confidence=scan_record.confidence,
            verdict_label=analysis.get("verdict_label", "INCONCLUSIVE"),
            xai_reasoning=xai,
            aggregated_metrics=scan_record.aggregated_metrics,
            detector_outputs=analysis.get("detector_outputs"),
            evidence_nodes=analysis.get("evidence_nodes"),
            ai_arbiter=analysis.get("ai_arbiter"),
            created_at=scan_record.created_at,
            completed_at=scan_record.completed_at
        )

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@router.post("/text", response_model=ScanDetailResponse)
async def scan_text(request: TextScanRequest, db: AsyncSession = Depends(get_db)):
    """Analyze text for BEC, urgency coercion, and financial scam patterns."""
    analysis = await forensic_pipeline.analyze_text(request.text)
    text_sha256 = hashlib.sha256(request.text.encode()).hexdigest()

    aggregated_metrics = analysis["metrics"]
    xai_summary = analysis["xai_reasoning"]["summary"]
    key_reasons = analysis["xai_reasoning"]["key_reasons"]

    scan_record = Scan(
        asset_type=AssetType.TEXT,
        file_name="scam_text_input.txt",
        file_sha256=text_sha256,
        file_size_bytes=len(request.text.encode()),
        mime_type="text/plain",
        status=ScanStatus.COMPLETED,
        risk_score=analysis["risk_score"],
        risk_level=analysis["risk_level"],
        confidence=analysis["confidence"],
        aggregated_metrics=aggregated_metrics,
        completed_at=datetime.now(timezone.utc)
    )
    db.add(scan_record)
    await db.commit()
    await db.refresh(scan_record)

    forensic_record = ForensicDetail(
        scan_id=scan_record.id,
        text_scam_analysis=analysis["detector_outputs"].get("text"),
        xai_reasoning={"summary": xai_summary, "key_reasons": key_reasons}
    )
    db.add(forensic_record)
    await db.commit()

    xai = XaiReasoning(summary=xai_summary, key_reasons=key_reasons)

    return ScanDetailResponse(
        scan_id=scan_record.id,
        asset_type=scan_record.asset_type,
        file_name=scan_record.file_name,
        file_sha256=scan_record.file_sha256,
        file_size_bytes=scan_record.file_size_bytes,
        mime_type=scan_record.mime_type,
        status=scan_record.status,
        risk_score=scan_record.risk_score,
        risk_level=scan_record.risk_level,
        confidence=scan_record.confidence,
        xai_reasoning=xai,
        aggregated_metrics=scan_record.aggregated_metrics,
        created_at=scan_record.created_at,
        completed_at=scan_record.completed_at
    )

@router.post("/url", response_model=ScanDetailResponse)
async def scan_url(request: UrlScanRequest, db: AsyncSession = Depends(get_db)):
    """Analyze URL string for typosquatting, domain age, and phishing threat indicators."""
    url_res = await url_scanner.analyze(request.url)
    reputation_res = await ThreatIntelService.query_reputation(request.url, "URL")
    url_sha256 = hashlib.sha256(request.url.encode()).hexdigest()

    aggregated_metrics = {
        "threat_intel_score": url_res.get("threat_intel_score", 0.0)
    }

    risk_score, risk_level, confidence, key_reasons = RiskAggregator.calculate_risk(
        aggregated_metrics, threat_boost=reputation_res.get("threat_boost", 0.0)
    )
    if url_res.get("indicators"):
        key_reasons.extend(url_res["indicators"])

    xai_summary = f"URL threat evaluation completed for {url_res.get('domain')}. Calibrated risk score is {risk_score}/100 ({risk_level.value})."

    scan_record = Scan(
        asset_type=AssetType.URL,
        file_name=request.url,
        file_sha256=url_sha256,
        file_size_bytes=len(request.url.encode()),
        mime_type="text/uri-list",
        status=ScanStatus.COMPLETED,
        risk_score=risk_score,
        risk_level=risk_level,
        confidence=confidence,
        aggregated_metrics=aggregated_metrics,
        completed_at=datetime.now(timezone.utc)
    )
    db.add(scan_record)
    await db.commit()
    await db.refresh(scan_record)

    forensic_record = ForensicDetail(
        scan_id=scan_record.id,
        metadata_exif={"url_analysis": url_res, "reputation": reputation_res},
        xai_reasoning={"summary": xai_summary, "key_reasons": key_reasons}
    )
    db.add(forensic_record)
    await db.commit()

    xai = XaiReasoning(summary=xai_summary, key_reasons=key_reasons)

    return ScanDetailResponse(
        scan_id=scan_record.id,
        asset_type=scan_record.asset_type,
        file_name=scan_record.file_name,
        file_sha256=scan_record.file_sha256,
        file_size_bytes=scan_record.file_size_bytes,
        mime_type=scan_record.mime_type,
        status=scan_record.status,
        risk_score=scan_record.risk_score,
        risk_level=scan_record.risk_level,
        confidence=scan_record.confidence,
        xai_reasoning=xai,
        aggregated_metrics=scan_record.aggregated_metrics,
        created_at=scan_record.created_at,
        completed_at=scan_record.completed_at
    )


@router.post("/copilot/query")
async def copilot_query(request: dict):
    """Factual, evidence-backed AI Security Copilot query endpoint."""
    from app.ai.llm_explanation import LLMExplanationService
    
    question = request.get("question", "")
    analysis_context = request.get("analysis_context", {})
    
    response = LLMExplanationService.answer_copilot_question(question, analysis_context)
    return response

