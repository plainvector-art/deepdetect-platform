# DeepDetect XAI - Enterprise AI Cybersecurity Platform
### Smart India Hackathon (SIH 2026) Candidate & Enterprise SaaS Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14.2.35-000000.svg)](https://nextjs.org/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.4-38B2AC.svg)](https://tailwindcss.com/)

**DeepDetect** is an enterprise-grade Explainable AI (XAI) Cybersecurity Platform engineered to detect, analyze, and mitigate complex digital threats across **9 core modalities**:

- 🖼️ **Image Deepfakes** (Facial boundary anomalies, spectral noise artifacts, Error Level Analysis)
- 🎥 **Video Deepfakes** (Inter-frame temporal consistency & optical flow jitter checks)
- 🎙️ **Voice Cloning** (Neural speech synthesis detection via SpeechBrain spectral analysis)
- 📄 **Fake Documents** (PaddleOCR layout tampering, metadata alteration & EXIF traces)
- 💬 **Scam Messages** (BEC urgency coercion, NLP intent classification & financial fraud detection)
- 🌐 **Phishing URLs** (Typosquatting distance, domain age, WHOIS attributes & raw IP checks)
- 📱 **Fake QR Codes** (Quishing payload decoding & instant destination link evaluation)
- 🔒 **Malware Payloads** (ClamAV signature checks, entropy scanning & executable inspection)
- 🛡️ **Social Engineering** (LLM explanation service mapping tactics directly to MITRE ATT&CK)

---

## 🌟 Modern Design & Product Architecture

Inspired by **Microsoft Defender**, **CrowdStrike Falcon**, and **Cloudflare Dashboard**, DeepDetect features:

- **Enterprise Dark UI (`#090D16`)**: Minimal, professional glassmorphism paneling, 8-point grid layout, Inter typography, status badges, and smooth micro-animations.
- **Interactive UI Stack**: Powered by Next.js 14, TailwindCSS, Framer Motion, Recharts, Lucide Icons, `@tanstack/react-table`, `@tanstack/react-query`, and Zustand.
- **Evidence Fusion Engine**: Multi-modal score aggregation using weighted Bayesian consensus rather than single black-box models.
- **LLM Explanation Service**: Provides structured forensic summaries, evidence breakdowns, and actionable MITRE ATT&CK mitigation steps.
- **Cryptographic Chain of Custody**: SHA-256 hash chaining, timestamped custody logs, and tamper-evident digital signatures.
- **Threat Intelligence Integrations**: Live & cached lookups via VirusTotal, Google Safe Browsing, OpenPhish, WHOIS, AbuseIPDB, and CERT advisory feeds.

---

## 🏗️ System Architecture

```
                                  +-----------------------+
                                  |   Enterprise Web UI   |
                                  | Next.js 14 / Tailwind |
                                  +-----------+-----------+
                                              |
                                              v
                                  +-----------------------+
                                  | FastAPI Gateway       |
                                  | OAuth2 / JWT & RBAC   |
                                  +-----------+-----------+
                                              |
     +-------------------+--------------------+--------------------+-------------------+
     |                   |                    |                    |                   |
     v                   v                    v                    v                   v
+----------+       +----------+         +----------+         +----------+        +----------+
| Vision AI|       | Audio ML |         | Text NLP |         | OCR/Docs |        | Threat   |
| Face/ELA |       |SpeechBria|         | Scam/BEC |         | PaddleOCR|        | Intel/VT |
+----+-----+       +----+-----+         +----+-----+         +----+-----+        +----+-----+
     |                  |                    |                    |                   |
     +------------------+--------------------+--------------------+-------------------+
                                              |
                                              v
                                  +-----------------------+
                                  | Evidence Fusion Engine|
                                  | Bayesian Consensus &  |
                                  | LLM Explanation XAI   |
                                  +-----------+-----------+
                                              |
                                              v
                                  +-----------------------+
                                  | SQLite / Postgres DB  |
                                  | & MinIO Storage       |
                                  +-----------------------+
```

---

## 🚀 Quickstart Guide

### 1. Local Server Launch (Recommended for Demos)

#### Step 1: Start FastAPI Backend Server
```bash
cd backend
set PYTHONPATH=.
py -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
- **API Server**: `http://127.0.0.1:8000`
- **OpenAPI Schema**: `http://127.0.0.1:8000/api/v1/openapi.json`

#### Step 2: Start Next.js Frontend Server
```bash
cd frontend
npm install --legacy-peer-deps
npm run dev
```
- **Web Application Portal**: `http://localhost:3000`
- **Forensic Scanner Console**: `http://localhost:3000/scan`
- **Executive Dashboard**: `http://localhost:3000/dashboard`
- **Forensic Reports**: `http://localhost:3000/reports`
- **Enterprise Admin Console**: `http://localhost:3000/admin`

---

### 2. Docker Compose Deployment

```bash
# Clone the repository
git clone https://github.com/plainvector-art/deepdetect-platform.git
cd deepdetect-platform

# Launch full enterprise platform via Docker Compose
docker-compose up --build
```

---

## 🧩 Modular AI Architecture (`BaseDetector`)

Every AI engine implements a standardized lifecycle interface allowing models to be hot-swapped without system downtime:

```python
class BaseDetector(ABC):
    async def initialize(self) -> bool: ...
    async def predict(self, input_data, **kwargs) -> Dict[str, Any]: ...
    async def health(self) -> Dict[str, Any]: ...
    async def version(self) -> str: ...
    async def confidence(self, raw_score: float) -> float: ...
    async def metadata(self) -> Dict[str, Any]: ...
```

---

## 📊 API Endpoint Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/v1/healthz` | System liveness probe |
| `POST` | `/api/v1/auth/register` | Register user account |
| `POST` | `/api/v1/auth/login` | Authenticate & retrieve JWT token |
| `POST` | `/api/v1/scans/upload` | Submit image, audio, video, document, or malware asset for forensic scan |
| `POST` | `/api/v1/scans/text` | Evaluate text message for BEC & financial scam intent |
| `POST` | `/api/v1/scans/url` | Evaluate URL string for phishing indicators & WHOIS reputation |
| `GET` | `/api/v1/scans/{id}` | Fetch scan status & XAI forensic result |
| `GET` | `/api/v1/scans/{id}/report` | Download JSON, CSV, or PDF forensic report |
| `GET` | `/api/v1/admin/overview` | Fetch system health telemetry, active worker queues, and detector status |
| `GET` | `/api/v1/admin/logs` | Retrieve system audit & security logs |
| `GET` | `/api/v1/threat-intel/check` | Query threat intelligence reputation for a domain, URL, or IP |
| `GET` | `/api/v1/threat-intel/feed` | Streaming live global threat indicators |

---

## 🧪 Testing Strategy

Run the complete backend integration test suite:

```bash
cd backend
set PYTHONPATH=.
py -m pytest tests
```

---

## 📜 License

Distributed under the **MIT License**. Built for Smart India Hackathon (SIH 2026) & Enterprise AI Cybersecurity Deployment.
