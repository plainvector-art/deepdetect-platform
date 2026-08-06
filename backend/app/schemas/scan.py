from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum
from app.models.scan import AssetType, ScanStatus, RiskLevel

class FusionStrategy(str, Enum):
    BAYESIAN = "bayesian"
    VOTING = "voting"
    AVERAGING = "averaging"
    ENSEMBLE = "ensemble"

class ScanCreateResponse(BaseModel):
    scan_id: str
    status: ScanStatus
    message: str

class XaiReasoning(BaseModel):
    summary: str
    key_reasons: List[str]
    heatmap_url: Optional[str] = None

class ScanDetailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    scan_id: str
    asset_type: AssetType
    file_name: Optional[str] = None
    file_sha256: str
    file_size_bytes: Optional[int] = None
    mime_type: Optional[str] = None
    status: ScanStatus
    risk_score: Optional[float] = None
    risk_level: Optional[RiskLevel] = None
    confidence: Optional[float] = None
    fusion_strategy: Optional[str] = "bayesian"
    xai_reasoning: Optional[XaiReasoning] = None
    aggregated_metrics: Optional[Dict[str, Any]] = None
    detector_outputs: Optional[Dict[str, Any]] = None
    evidence_nodes: Optional[List[Dict[str, Any]]] = None
    verdict_label: Optional[str] = None
    ai_arbiter: Optional[Dict[str, Any]] = None
    created_at: datetime
    completed_at: Optional[datetime] = None


class TextScanRequest(BaseModel):
    text: str = Field(..., min_length=5, description="Text message or email body to evaluate for scam/BEC intent")
    fusion_strategy: Optional[FusionStrategy] = FusionStrategy.BAYESIAN

class UrlScanRequest(BaseModel):
    url: str = Field(..., description="Target URL to check against phishing/threat intelligence feeds")

class Base64ScanRequest(BaseModel):
    base64_data: str = Field(..., description="Base64 encoded string or Data URL (e.g. data:image/png;base64,...)")
    file_name: Optional[str] = Field("uploaded_asset.bin", description="Filename hint")
    asset_type: Optional[AssetType] = Field(AssetType.IMAGE, description="Asset modality type")
    fusion_strategy: Optional[FusionStrategy] = Field(FusionStrategy.BAYESIAN, description="Fusion algorithm: bayesian, voting, averaging, ensemble")

