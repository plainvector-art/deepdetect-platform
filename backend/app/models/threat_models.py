import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Enum as SQLEnum, JSON, Boolean, Text, Integer
from sqlalchemy.orm import relationship
import enum
from app.core.database import Base

class IOCCategory(str, enum.Enum):
    URL = "URL"
    DOMAIN = "DOMAIN"
    IP = "IP"
    FILE_HASH = "FILE_HASH"
    QR_CODE = "QR_CODE"
    PHONE = "PHONE"
    EMAIL = "EMAIL"

class ThreatIntelligence(Base):
    __tablename__ = "threat_intelligence"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    ioc_type = Column(SQLEnum(IOCCategory), nullable=False)
    ioc_value = Column(String(512), index=True, nullable=False)
    source_engine = Column(String(100), nullable=False)  # VirusTotal, AbuseIPDB, OpenPhish, WHOIS, SafeBrowsing, MITRE
    reputation_score = Column(Float, default=0.0)
    is_malicious = Column(Boolean, default=False)
    threat_category = Column(String(100), nullable=True)
    raw_response = Column(JSON, nullable=True)
    cached_until = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class Evidence(Base):
    __tablename__ = "evidences"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    scan_id = Column(String(36), ForeignKey("scans.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    evidence_type = Column(String(100), nullable=False)  # Face, Spectrum, ELA, Metadata, Text, Network, Malware
    severity = Column(String(20), default="INFO")
    confidence_weight = Column(Float, default=1.0)
    detail_json = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class Recommendations(Base):
    __tablename__ = "recommendations"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    scan_id = Column(String(36), ForeignKey("scans.id", ondelete="CASCADE"), nullable=False)
    action_item = Column(String(512), nullable=False)
    category = Column(String(100), default="MITIGATION")
    priority = Column(String(20), default="HIGH")
    mitigation_steps = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class AuditLogs(Base):
    __tablename__ = "audit_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), nullable=True)
    action = Column(String(100), nullable=False)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(255), nullable=True)
    status = Column(String(20), default="SUCCESS")
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class ChainOfCustody(Base):
    __tablename__ = "chain_of_custody"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    scan_id = Column(String(36), ForeignKey("scans.id", ondelete="CASCADE"), nullable=False, unique=True)
    initial_sha256 = Column(String(64), nullable=False)
    current_sha256 = Column(String(64), nullable=False)
    custody_logs = Column(JSON, nullable=False)  # array of timestamped hash checkpoints
    verification_signature = Column(String(255), nullable=True)
    is_tampered = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class ApiKeys(Base):
    __tablename__ = "api_keys"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    key_name = Column(String(100), nullable=False)
    api_key_hash = Column(String(255), nullable=False, unique=True)
    key_prefix = Column(String(10), nullable=False)
    requests_count = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    last_used_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

class Notifications(Base):
    __tablename__ = "notifications"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), nullable=True)
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    severity = Column(String(20), default="INFO")  # INFO, WARNING, DANGER, SUCCESS
    is_read = Column(Boolean, default=False)
    link = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
