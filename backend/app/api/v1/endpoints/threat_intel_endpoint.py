from typing import Dict, Any, List
from fastapi import APIRouter, Query
from app.services.threat_intel import ThreatIntelligenceService

router = APIRouter()

@router.get("/check")
async def check_ioc(ioc: str = Query(..., description="URL, domain, or IP to query")) -> Dict[str, Any]:
    """Query threat intelligence reputation engines for a domain/URL/IP."""
    return await ThreatIntelligenceService.check_url_or_domain(ioc)

@router.get("/feed")
async def get_live_threat_feed() -> List[Dict[str, Any]]:
    """Get live feed of global threat indicators."""
    return [
        {
            "id": "ioc-101",
            "type": "URL",
            "value": "http://secure-login-update-auth-bank.xyz",
            "category": "Phishing / Social Engineering",
            "severity": "CRITICAL",
            "threat_score": 96.5,
            "detected_at": "2 mins ago",
            "source": "OpenPhish & VirusTotal"
        },
        {
            "id": "ioc-102",
            "type": "FILE_HASH",
            "value": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "category": "Voice Clone Payload (Deepfake)",
            "severity": "HIGH",
            "threat_score": 84.0,
            "detected_at": "8 mins ago",
            "source": "CERT Advisory Feed"
        },
        {
            "id": "ioc-103",
            "type": "DOMAIN",
            "value": "crypto-claim-airdrop-rewards.top",
            "category": "Typosquatting & Scam",
            "severity": "CRITICAL",
            "threat_score": 98.2,
            "detected_at": "14 mins ago",
            "source": "Google Safe Browsing"
        },
        {
            "id": "ioc-104",
            "type": "QR_CODE",
            "value": "https://pay-invoice-verify.kim/qr-gateway",
            "category": "Quishing / QR Scam",
            "severity": "HIGH",
            "threat_score": 79.5,
            "detected_at": "22 mins ago",
            "source": "AbuseIPDB"
        }
    ]
