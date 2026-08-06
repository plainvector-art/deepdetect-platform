# DeepDetect XAI - Enterprise AI Cybersecurity Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14.2.35-000000.svg)](https://nextjs.org/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.4-38B2AC.svg)](https://tailwindcss.com/)

**DeepDetect** is an enterprise-grade Explainable AI (XAI) Cybersecurity Platform engineered to detect, analyze, and mitigate complex digital threats across **multi-modal media and threat intelligence feeds**:

- 🖼️ **Image Deepfakes** (`FacialForensicsDetector`): Facial spatial gradient variance, OpenCV face region ROI alignment, and Error Level Analysis (ELA).
- 🎙️ **Voice Cloning** (`AudioSpectralSyntheticsDetector`): FFT zero-crossing rate (ZCR), spectral roll-off ratio, and pitch jitter acoustic analysis.
- 💬 **Scam & BEC Messages** (`KeywordPatternScamClassifier`): Urgency manipulation coercion, BEC intent pattern matching, and sentence length burstiness.
- 🌐 **Phishing URLs & Typosquatting** (`URLPatternScanner`): Levenshtein edit distance, suspicious TLD reputation, numeric substitution, and direct IP host checks.
- 📄 **Fake Documents** (`DocumentOCRAnalyzer`): Layout structural verification and OCR text extraction.
- 🔒 **Malware Payloads** (`ClamAVScanner`): Binary signature scanning, entropy inspection, and transparent heuristic fallback mode.
- 🛡️ **Threat Intelligence Service**: Reputation rules engine, DNS resolution checks, and MITRE ATT&CK taxonomy mapping.

---

## 🌟 Key Platform Capabilities

- **Multi-Modal Result Fusion Strategies**: Combine detector outputs dynamically using **Bayesian Consensus**, **Weighted Voting**, **Score Averaging**, or **Learned Ensemble**.
- **Flexible Data Ingestion**: Upload physical media files, paste raw Base64 data strings/URLs, submit text messages, or check suspicious URLs.
- **Standalone Model Execution**: Run individual detection models independently (`POST /api/v1/models/{model_id}/predict`) to isolate model performance.
- **Transparent Execution Mode Disclosure**: Every detector output explicitly discloses its operational mode (`"live-model"`, `"live-binary"`, `"rule-pattern-classifier"`, `"spectral-fft-acoustic-heuristic"`, `"heuristic-fallback"`).
- **Single-Command Local Launcher**: Start full FastAPI backend and Next.js frontend with one command: `py scripts/start_all.py`.

---

## 🚀 Quickstart Guide

### 1. One-Command Launch (Recommended for Local Dev & Demos)

```bash
# Clone the repository
git clone https://github.com/plainvector-art/deepdetect-platform.git
cd deepdetect-platform

# Install backend dependencies
cd backend
pip install -r requirements.txt
cd ..

# Install frontend dependencies
cd frontend
npm install --legacy-peer-deps
cd ..

# Launch FastAPI backend & Next.js frontend concurrently
py scripts/start_all.py
```

- 🌐 **Web Dashboard Portal**: [http://localhost:3000](http://localhost:3000)
- 🔍 **Forensic Scanner Console**: [http://localhost:3000/scan](http://localhost:3000/scan)
- 📊 **Scan History & Audit Logs**: [http://localhost:3000/history](http://localhost:3000/history)
- 📖 **OpenAPI Swagger Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

### 2. Docker Deployment

```bash
docker-compose up --build
```

---

## 📊 API Endpoint Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/v1/healthz` | Liveness health probe |
| `POST` | `/api/v1/auth/register` | Register user account |
| `POST` | `/api/v1/auth/login` | Authenticate & retrieve JWT access token |
| `POST` | `/api/v1/scans/upload` | Scan uploaded media asset with configurable fusion strategy |
| `POST` | `/api/v1/scans/base64` | Submit raw Base64 data string for forensic scan |
| `POST` | `/api/v1/scans/text` | Evaluate text message for BEC & phishing intent |
| `POST` | `/api/v1/scans/url` | Evaluate URL string for typosquatting & phishing |
| `GET` | `/api/v1/scans/history` | Fetch paginated scan history records |
| `GET` | `/api/v1/scans/{id}` | Fetch scan result & XAI forensic reasoning |
| `GET` | `/api/v1/models` | List integrated detection models & catalog metadata |
| `POST` | `/api/v1/models/{model_id}/predict` | Run an individual detection model standalone |
| `GET` | `/api/v1/threat-intel/check` | Query domain/IP threat intelligence reputation |

---

## 🧪 Running Unit Tests

Run the complete backend integration test suite:

```bash
cd backend
py -m pytest
```

---

## 📜 License

Distributed under the **MIT License**. Built for Enterprise AI Cybersecurity Deployment.
