# DeepDetect AI Platform — System Architecture & Forensic Pipeline Specification

## 1. High-Level System Architecture

```mermaid
graph TD
    Client["Next.js 14 Frontend SaaS Dashboard"] -->|REST / Multipart API| Gateway["FastAPI API Gateway"]
    Gateway --> Auth["JWT & RBAC Security Layer"]
    Gateway --> Pipeline["MultiModalForensicPipeline"]

    subgraph Modality Detectors
        Pipeline --> ELA["ELADetector (Error Level Analysis)"]
        Pipeline --> Face["DeepfakeFaceDetector (InsightFace)"]
        Pipeline --> Spectral["SpectralForensicsDetector (FFT Noise Floor)"]
        Pipeline --> Audio["SpeechBrainAudioDetector (Voice Synth)"]
        Pipeline --> Temporal["TemporalVideoAnalyzer (Optical Flow)"]
        Pipeline --> EXIF["EXIFDetector v3.0 (ExifTool / Piexif / PNG Prompt Chunks)"]
        Pipeline --> Malware["ClamAVScanner (Malware Payloads)"]
        Pipeline --> URL["URLScanner & ThreatIntelService"]
    end

    Pipeline --> Calibration["ConfidenceCalibrator (Temperature Scaling)"]
    Pipeline --> Fusion["EvidenceFusionEngine (Bayesian Consensus)"]
    Pipeline --> Arbiter["FreeAIArbiter (Ollama / Hugging Face / Zero-Cost Rules)"]
    Pipeline --> RAG["RAGThreatKnowledgeService (MITRE / CISA Vector Store)"]
    Pipeline --> XAI["LLMExplanationService (Copilot & Report Generator)"]

    Fusion --> DB[("PostgreSQL / SQLite Database")]
    Metrics["Prometheus / Metrics Exporter"] <-- Gateway
```

---

## 2. Evidence Fusion & Verdict Tier Classification

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Gateway as FastAPI Gateway
    participant Pipeline as MultiModal Pipeline
    participant Fusion as Evidence Fusion Engine
    participant Arbiter as Free AI Arbiter
    participant Copilot as AI Security Copilot

    User->>Gateway: POST /api/v1/scans/upload (Media File)
    Gateway->>Pipeline: analyze_file(temp_path, asset_type)
    Pipeline->>Pipeline: Execute parallel modal detectors
    Pipeline->>Fusion: fuse_evidence(detector_outputs, metrics)
    Fusion->>Fusion: Calculate weighted Bayesian score & consensus
    Pipeline->>Arbiter: evaluate_flagging_decision(...)
    Arbiter->>Pipeline: Return flag/clear decision & reasoning
    Pipeline->>Copilot: generate_explanation(...)
    Pipeline->>Gateway: Return ScanDetailResponse JSON
    Gateway->>User: Display dynamic ThreatScoreGauge & EXIF Metadata
```

---

## 3. Calibrated Verdict Tiers

| Threat Score Cutoff | Verdict Tier | Risk Level | Operational Action |
| :--- | :--- | :--- | :--- |
| **0.0 - 15.0** | `AUTHENTIC` | `LOW` | Asset verified natural. Safe to proceed. |
| **15.1 - 35.0** | `LIKELY_AUTHENTIC` | `LOW` | Asset passed primary forgery checks. |
| **35.1 - 50.0** | `INCONCLUSIVE` | `MEDIUM` | Non-uniform compression noise; minor secondary inspection. |
| **50.1 - 65.0** | `SUSPICIOUS` | `MEDIUM` | Localized boundary anomalies flagged for review. |
| **65.1 - 82.0** | `LIKELY_AI_GENERATED` | `HIGH` | High-confidence synthetic generation markers. |
| **82.1 - 100.0** | `HIGH_CONFIDENCE_AI_GENERATED` | `CRITICAL` | Proven synthetic AI generation or malware payload. Quarantine asset. |

---

## 4. Threat Intelligence Vector RAG Knowledge Base

The platform automatically ingests and ranks security advisories from:
- **MITRE ATT&CK**: T1566 (Phishing/Impersonation), T1588.002 (Tooling/GenAI), T1204 (Execution).
- **CISA Security Bulletins**: Audio voice cloning in BEC financial workflows.
- **CERT-In Advisories**: Quishing (QR code phishing) and credential harvest URL redirection.
- **RBI Guidance**: Passbook and digital identity document manipulation.

---

## 5. Deployment & Observability

- **API Documentation**: Open [http://127.0.0.1:8000/api/v1/openapi.json](http://127.0.0.1:8000/api/v1/openapi.json)
- **Prometheus Telemetry**: Open [http://127.0.0.1:8000/metrics](http://127.0.0.1:8000/metrics)
- **Frontend Dashboard**: Open [http://localhost:3000](http://localhost:3000)
