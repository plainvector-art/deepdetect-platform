from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.core.database import get_db
from app.models.scan import Scan
from app.models.forensic import ForensicDetail
from app.services.report_service import PDFReportGenerator

router = APIRouter()

@router.get("/{scan_id}/report")
async def get_scan_report(scan_id: str, format: str = "json", db: AsyncSession = Depends(get_db)):
    """
    Fetch downloadable JSON or PDF forensic report for a completed scan.
    """
    result = await db.execute(select(Scan).where(Scan.id == scan_id))
    scan = result.scalars().first()
    if not scan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scan job not found.")

    f_result = await db.execute(select(ForensicDetail).where(ForensicDetail.scan_id == scan.id))
    forensic = f_result.scalars().first()

    scan_dict = {
        "id": scan.id,
        "asset_type": scan.asset_type.value if hasattr(scan.asset_type, "value") else str(scan.asset_type),
        "file_name": scan.file_name,
        "file_sha256": scan.file_sha256,
        "file_size_bytes": scan.file_size_bytes,
        "mime_type": scan.mime_type,
        "risk_score": scan.risk_score,
        "risk_level": scan.risk_level.value if hasattr(scan.risk_level, "value") else str(scan.risk_level),
        "confidence": scan.confidence,
        "aggregated_metrics": scan.aggregated_metrics
    }

    forensic_dict = {
        "xai_reasoning": forensic.xai_reasoning if forensic else {},
        "deepfake_metrics": forensic.deepfake_metrics if forensic else {},
        "metadata_exif": forensic.metadata_exif if forensic else {}
    }

    report_payload = PDFReportGenerator.generate_report_dict(scan_dict, forensic_dict)

    if format.lower() == "json":
        return report_payload
    elif format.lower() == "csv":
        csv_data = PDFReportGenerator.export_csv(report_payload)
        return Response(content=csv_data, media_type="text/csv", headers={"Content-Disposition": f"attachment; filename=forensic_report_{scan_id[:8]}.csv"})
    else:
        # Return plain text formatted report string representation
        report_str = f"DEEPDETECT ENTERPRISE FORENSIC REPORT\n" \
                     f"Report ID: {report_payload['report_metadata']['report_id']}\n" \
                     f"File: {scan.file_name} (SHA-256: {scan.file_sha256})\n" \
                     f"Risk Score: {scan.risk_score}/100 ({scan.risk_level})\n" \
                     f"Verdict: {report_payload['risk_assessment'].get('verdict_label', 'INCONCLUSIVE')}\n\n" \
                     f"Executive Summary:\n{report_payload['explainable_evidence'].get('summary', '')}\n\n" \
                     f"Chain of Custody Signature: {report_payload['chain_of_custody']['signature_hash']}\n"

        return Response(content=report_str, media_type="text/plain", headers={"Content-Disposition": f"attachment; filename=report_{scan_id[:8]}.txt"})
