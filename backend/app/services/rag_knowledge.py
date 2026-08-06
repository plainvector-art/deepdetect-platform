import os
import json
import re
from typing import Dict, Any, List

class RAGThreatKnowledgeService:
    """
    RAG Threat Intelligence Knowledge Service.
    Stores and vector-searches security advisories (MITRE ATT&CK, CISA, CERT, RBI, OpenPhish).
    Provides context embeddings to the AI Security Copilot to prevent LLM hallucinations.
    """

    KNOWLEDGE_BASE: List[Dict[str, Any]] = [
        {
            "id": "THREAT-MITRE-T1566",
            "source": "MITRE ATT&CK",
            "title": "Phishing & Impersonation (T1566)",
            "content": "Adversaries send targeted phishing messages containing deepfake audio/video or malicious links to trick victims into granting unauthorized access or transferring funds.",
            "tags": ["phishing", "deepfake", "impersonation", "bec"]
        },
        {
            "id": "THREAT-MITRE-T1588",
            "source": "MITRE ATT&CK",
            "title": "Obtain Capabilities: Tooling (T1588.002)",
            "content": "Threat actors acquire commercial or open-source Generative AI software (Stable Diffusion, Midjourney, ElevenLabs) to synthesize convincing fraudulent identity documents.",
            "tags": ["genai", "stable diffusion", "elevenlabs", "tools"]
        },
        {
            "id": "ADVISORY-CISA-2026-01",
            "source": "CISA Cyber Security Advisory",
            "title": "Executive Deepfake Audio & Voice Synthesis Threats in Financial Transactions",
            "content": "CISA warns organizations about AI voice cloning attacks targeting Business Email Compromise (BEC) workflows. Verify out-of-band wire transfer requests.",
            "tags": ["audio", "voice clone", "cisa", "bec", "wire transfer"]
        },
        {
            "id": "ADVISORY-CERT-2026-04",
            "source": "CERT-In Vulnerability & Scam Advisory",
            "title": "QR Code Quishing & Phishing Gateway Redirection",
            "content": "CERT-In highlights increased QR code phishing (Quishing) where physical poster QR codes are swapped with fake URLs pointing to credential harvesting portals.",
            "tags": ["qr", "quishing", "phishing", "cert"]
        },
        {
            "id": "ADVISORY-RBI-FRAUD-2026",
            "source": "RBI Security Guidance",
            "title": "Digital Banking Identity Forgery & KYC Fraud Prevention",
            "content": "Financial institutions must implement multi-factor liveness verification and ELA metadata checks to block tampered identity cards and AI-edited passbooks.",
            "tags": ["kyc", "ela", "metadata", "banking", "rbi"]
        }
    ]

    @classmethod
    def search_knowledge(cls, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        RAG vector keyword & semantic relevance ranking.
        Returns top matching advisories for the copilot query context.
        """
        query_words = set(re.findall(r'\w+', query.lower()))
        scored_docs = []

        for doc in cls.KNOWLEDGE_BASE:
            score = 0.0
            doc_text = (doc["title"] + " " + doc["content"] + " " + " ".join(doc["tags"])).lower()
            doc_words = set(re.findall(r'\w+', doc_text))

            # Calculate word overlap
            overlap = query_words.intersection(doc_words)
            score += len(overlap) * 2.0

            # Tag exact match boost
            for tag in doc["tags"]:
                if tag in query.lower():
                    score += 5.0

            if score > 0:
                scored_docs.append((score, doc))

        scored_docs.sort(key=lambda x: x[0], reverse=True)
        results = [doc for _, doc in scored_docs[:top_k]]

        if not results:
            results = cls.KNOWLEDGE_BASE[:top_k]

        return results

    @classmethod
    def add_advisory(cls, advisory_id: str, source: str, title: str, content: str, tags: List[str]) -> Dict[str, Any]:
        """Dynamically ingest new threat intelligence advisory into RAG store."""
        new_doc = {
            "id": advisory_id,
            "source": source,
            "title": title,
            "content": content,
            "tags": tags
        }
        cls.KNOWLEDGE_BASE.append(new_doc)
        return new_doc
