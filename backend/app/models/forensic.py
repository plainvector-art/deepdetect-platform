import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base

class ForensicDetail(Base):
    __tablename__ = "forensic_details"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    scan_id = Column(String(36), ForeignKey("scans.id", ondelete="CASCADE"), nullable=False, unique=True)
    deepfake_metrics = Column(JSON, nullable=True)
    ocr_extracted_text = Column(JSON, nullable=True)
    audio_analysis = Column(JSON, nullable=True)
    text_scam_analysis = Column(JSON, nullable=True)
    metadata_exif = Column(JSON, nullable=True)
    heatmap_storage_uri = Column(String(512), nullable=True)
    xai_reasoning = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    scan = relationship("Scan", back_populates="forensic_detail")
