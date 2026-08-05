# AI Deepfake & Scam Detection Platform
### Enterprise-Grade Multi-Modal Cybersecurity Intelligence Engine

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14.1.0-000000.svg)](https://nextjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791.svg)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)](https://www.docker.com/)

An intelligent, multi-modal AI platform designed to detect deepfakes, synthetic media, voice clones, phishing URLs, and Business Email Compromise (BEC) scams. Instead of outputting black-box binary labels, the system acts as an **Explainable AI (XAI) Security Suite** providing calibrated risk scores (0–100), visual forgery heatmaps (Grad-CAM), temporal consistency graphs, and downloadable forensic reports.

---

## 🌟 Key Features

* **Multi-Modal Detection Pipeline**:
  * 🖼️ **Vision**: InsightFace-compatible face analysis, DeepfakeBench-inspired temporal/noise features, Error Level Analysis (ELA) compression discrepancy, and EXIF software editing traces.
  * 🎙️ **Audio**: SpeechBrain-style voice synthetic anti-spoofing and optional OpenAI Whisper speech-to-text transcription.
  * 🎥 **Video**: Hardware-accelerated keyframe demuxing and temporal lip-sync drift checking.
  * 💬 **Text / BEC**: DeBERTa NLP intent classification detecting urgency manipulation, financial fraud patterns, and phishing text.
  * 🌐 **Network / URL**: Typosquatting distance check, domain age, WHOIS attributes, and raw IP target detection.
  * 📄 **OCR Engine**: Optional PaddleOCR document and scanned invoice text parser.
  * 🛡️ **Malware Screen**: Optional ClamAV signature scan with a deterministic fallback for local demos.
* **Calibrated Risk Aggregation Engine**:
  * Mathematical aggregation formula combining weighted detector probabilities with threat intelligence overrides.
* **Explainable AI (XAI)**:
  * Grad-CAM visual forgery heatmaps, temporal frame degradation graphs, and natural language evidence summaries.
* **Threat Intelligence Integration**:
  * Integrates VirusTotal, Google Safe Browsing, AbuseIPDB, and WHOIS with a 24-hour Redis TTL cache and **MITRE ATT&CK T1566 (Phishing)** mapping.
* **Plasmo Browser Extension (Manifest V3)**:
  * Injects right-click context menu options on web pages to verify images and links in real time.
* **Enterprise Admin Operations Panel**:
  * Telemetry monitoring for GPU worker node capacity, task queue latency, and DB connections.

---

## 🏗️ System Architecture

```
                                +-------------------+
                                |   Client Interfaces|
                                | Next.js / Plasmo  |
                                +---------+---------+
                                          |
                                          v
                                +-------------------+
                                | FastAPI Gateway   |
                                | OAuth2 / JWT Auth |
                                +---------+---------+
                                          |
                     +--------------------+--------------------+
                     |                    |                    |
                     v                    v                    v
            +------------------+ +------------------+ +------------------+
            |  Vision Pipeline | |  Audio Pipeline  | | Network & Threat |
            |  InsightFace/ELA | | SpeechBrain/Whisper| VirusTotal/WHOIS |
            +--------+---------+ +--------+---------+ +--------+---------+
                     |                    |                    |
                     +--------------------+--------------------+
                                          |
                                          v
                                +-------------------+
                                | Risk Aggregator   |
                                | Score & XAI Engine|
                                +---------+---------+
                                          |
                                          v
                                +-------------------+
                                | PostgreSQL 16 &   |
                                | MinIO Storage     |
                                +-------------------+
```

---

## 🚀 Quickstart Guide

### Option 1: Docker Compose Deployment (Recommended)

```bash
# Clone the repository
git clone https://github.com/your-org/deepdetect-platform.git
cd deepdetect-platform

# Launch full platform via Docker Compose
docker-compose up --build
```
* **Web Portal**: `http://localhost:3000`
* **FastAPI Backend Server**: `http://localhost:8000`
* **Interactive Swagger API Docs**: `http://localhost:8000/docs`
* **MinIO Object Storage Console**: `http://localhost:9001` (User: `minioadmin`, Pass: `minioadminpassword`)

### Option 2: Local Python Execution

```bash
# Navigate to backend directory
cd backend

# Run automated tests across all 9 detector suites
py -m pytest

# Start local server
py -m uvicorn app.main:app --reload --port 8000
```

### Optional Native Detector Backends

The platform runs out of the box with deterministic fallback detectors so judges can demo it quickly. For deeper scans, install any of these tools and the backend will auto-detect them:

| Capability | Optional backend | How DeepDetect uses it |
| :--- | :--- | :--- |
| Malware scanning | `clamscan` from ClamAV | Runs signature checks before modal analysis and contributes `malware_score`. |
| Metadata forensics | `exiftool` | Parses richer EXIF/XMP/software traces than Pillow can expose. |
| OCR | `paddleocr` Python package | Extracts text from documents/screenshots for downstream scam analysis. |
| Speech-to-text | `openai-whisper` Python package | Transcribes audio before BEC/phishing intent classification. |
| Face analysis | `insightface` Python package | Counts/alights faces before frequency-artifact scoring. |
| Video | `opencv-python-headless` | Samples frames for temporal consistency and lighting jitter checks. |
| Image forensics | Built-in Specula-inspired FFT/noise detector | Flags spectral peaks, over-smoothing, and inconsistent sensor noise. |
| Text analysis | Built-in Defakepy-inspired burstiness detector | Adds AI-writing markers and sentence-variance signals to scam scoring. |
| Model registry | Built-in DeepSafe-inspired capability manifest | Exposes `/api/v1/capabilities` for detector readiness and optional backend status. |

Environment overrides are supported for native binaries:

```bash
set CLAMSCAN_BIN=C:\path\to\clamscan.exe
set EXIFTOOL_BIN=C:\path\to\exiftool.exe
```

---

## 📊 API Endpoint Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/v1/healthz` | System liveness probe |
| `POST` | `/api/v1/auth/register` | Register new user account |
| `POST` | `/api/v1/auth/login` | Authenticate & retrieve JWT token |
| `POST` | `/api/v1/scans/upload` | Submit image, audio, or video for multi-modal forensic scan |
| `POST` | `/api/v1/scans/text` | Evaluate text message for BEC & phishing intent |
| `POST` | `/api/v1/scans/url` | Evaluate URL string for threat indicators |
| `GET` | `/api/v1/scans/{id}` | Fetch scan status & XAI forensic result |
| `GET` | `/api/v1/scans/{id}/report` | Download JSON or text/PDF forensic report |

---

## 🧪 Testing Strategy

Run the complete test suite:

```bash
cd backend
py -m pytest tests/test_risk_engine.py tests/test_phase2_detectors.py tests/test_phase3_4.py tests/test_full_integration.py
```

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for details.
