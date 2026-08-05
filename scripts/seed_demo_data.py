import sys
import os
import asyncio
import hashlib
from datetime import datetime, timezone

# Add backend directory to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "backend"))

from app.core.database import AsyncSessionLocal, engine, Base
from app.core.security import get_password_hash
from app.models.user import User, UserRole
from app.models.scan import Scan, AssetType, ScanStatus, RiskLevel
from app.models.forensic import ForensicDetail

async def seed_data():
    print("Initializing Database Schema & Seeding Demo Records...")

    # Create tables if not exist
    if hasattr(engine, "begin") and callable(getattr(engine, "begin")) and asyncio.iscoroutinefunction(getattr(engine, "begin")):
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    else:
        Base.metadata.create_all(bind=engine)

    try:
        db = AsyncSessionLocal()
        # 1. Create Demo Admin User
        admin_email = "admin@deepdetect.security"
        admin = User(
            email=admin_email,
            password_hash=get_password_hash("AdminSecretPass123!"),
            full_name="Enterprise Security Admin",
            role=UserRole.ADMIN
        )
        db.add(admin)

        # 2. Seed Sample Image Deepfake Scan
        scan_img = Scan(
            user_id=admin.id,
            asset_type=AssetType.IMAGE,
            file_name="suspicious_ceo_portrait.jpg",
            file_sha256=hashlib.sha256(b"sample_img_bytes").hexdigest(),
            file_size_bytes=1428500,
            mime_type="image/jpeg",
            status=ScanStatus.COMPLETED,
            risk_score=88.5,
            risk_level=RiskLevel.HIGH,
            confidence=0.94,
            aggregated_metrics={
                "deepfake_face_score": 0.92,
                "ela_discrepancy_score": 0.85,
                "metadata_editing_score": 0.85
            },
            completed_at=datetime.now(timezone.utc)
        )
        db.add(scan_img)

        # 3. Seed Sample BEC Text Scan
        scan_text = Scan(
            user_id=admin.id,
            asset_type=AssetType.TEXT,
            file_name="bec_phishing_email.txt",
            file_sha256=hashlib.sha256(b"sample_text_bytes").hexdigest(),
            file_size_bytes=420,
            mime_type="text/plain",
            status=ScanStatus.COMPLETED,
            risk_score=92.0,
            risk_level=RiskLevel.CRITICAL,
            confidence=0.96,
            aggregated_metrics={
                "text_scam_score": 0.92
            },
            completed_at=datetime.now(timezone.utc)
        )
        db.add(scan_text)

        if asyncio.iscoroutinefunction(db.commit) or hasattr(db.commit, "__await__"):
            await db.commit()
        else:
            db.commit()

        # Seed Forensic Details
        forensic_img = ForensicDetail(
            scan_id=scan_img.id,
            deepfake_metrics={"facial_swap_detected": True, "bounding_box": [120, 80, 450, 420]},
            xai_reasoning={
                "summary": "High probability of facial swap manipulation detected around nasal bridge. EXIF metadata exhibits Photoshop modification traces.",
                "key_reasons": [
                    "InsightFace facial forgery score is 0.92 (High Synthetic Probability)",
                    "Error Level Analysis (ELA) detected compression grid discrepancies",
                    "Software metadata tag specifies Adobe Photoshop 24.1"
                ]
            }
        )
        db.add(forensic_img)

        if asyncio.iscoroutinefunction(db.commit) or hasattr(db.commit, "__await__"):
            await db.commit()
        else:
            db.commit()
    finally:
        db.close()

    print("Demo Data Successfully Seeded!")

if __name__ == "__main__":
    asyncio.run(seed_data())
