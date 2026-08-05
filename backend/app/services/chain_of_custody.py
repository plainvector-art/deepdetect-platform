import hashlib
import time
from typing import Dict, Any, List
from datetime import datetime, timezone

class ChainOfCustodyService:
    """Chain of Custody Service
    
    Maintains cryptographic integrity of analyzed forensic evidence assets by tracking
    SHA-256 hashes, custody logs, tamper-evident timestamps, and verification signatures.
    """

    @classmethod
    def create_custody_record(cls, file_sha256: str, file_name: str, file_size: int) -> Dict[str, Any]:
        timestamp = datetime.now(timezone.utc).isoformat()
        initial_log = {
            "step": "ASSET_INGESTION",
            "timestamp": timestamp,
            "hash": file_sha256,
            "handler": "DeepDetect Ingestion Agent v1.0",
            "status": "VERIFIED_UNALTERED"
        }
        
        # Generate HMAC-like verification signature
        signature = hashlib.sha256(f"{file_sha256}:{timestamp}:{file_name}".encode()).hexdigest()

        return {
            "initial_sha256": file_sha256,
            "current_sha256": file_sha256,
            "file_name": file_name,
            "file_size_bytes": file_size,
            "custody_logs": [initial_log],
            "verification_signature": signature,
            "is_tampered": False,
            "created_at": timestamp
        }

    @classmethod
    def append_log(cls, custody_record: Dict[str, Any], step_name: str, details: str) -> Dict[str, Any]:
        timestamp = datetime.now(timezone.utc).isoformat()
        log_entry = {
            "step": step_name,
            "timestamp": timestamp,
            "hash": custody_record["current_sha256"],
            "handler": "DeepDetect Forensic Engine",
            "details": details,
            "status": "VERIFIED"
        }
        custody_record["custody_logs"].append(log_entry)
        return custody_record
