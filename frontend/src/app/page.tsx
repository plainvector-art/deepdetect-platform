'use client';

import React from 'react';
import Link from 'next/link';
import Navbar from '@/components/common/Navbar';
import {
  ShieldCheck,
  ArrowRight,
  BrainCircuit,
  Activity,
  AudioWaveform,
  Radar,
  Lock,
  Search,
  CheckCircle2,
  AlertTriangle,
  Zap,
  Globe,
  FileCode,
  QrCode,
  Terminal,
  Cpu,
  Layers,
  Sparkles,
  HelpCircle,
  ExternalLink,
  ChevronDown
} from 'lucide-react';

const capabilities = [
  { title: 'Image Deepfakes', desc: 'Facial manipulation detection, boundary inconsistency & ELA error grid analysis.', icon: BrainCircuit, tag: 'Vision AI' },
  { title: 'Video Deepfakes', desc: 'Temporal inter-frame spectral flicker detection and optical flow tracking.', icon: Activity, tag: 'Temporal ML' },
  { title: 'Voice Cloning', desc: 'Neural speech synthesis detection via SpeechBrain spectral distribution.', icon: AudioWaveform, tag: 'Audio Forensics' },
  { title: 'Fake Documents', desc: 'PaddleOCR layout tampering, metadata alteration & font anomaly verification.', icon: FileCode, tag: 'Document Security' },
  { title: 'Scam Messages', desc: 'BEC financial coercion, urgency manipulation & NLP intent analysis.', icon: Search, tag: 'NLP Engine' },
  { title: 'Phishing URLs', desc: 'Typosquatting detection, WHOIS age checks & OpenPhish reputation feeds.', icon: Globe, tag: 'Domain Threat' },
  { title: 'Fake QR Codes', desc: 'Quishing payload decoding with instant destination link sandbox evaluation.', icon: QrCode, tag: 'Quishing Shield' },
  { title: 'Malware Payloads', desc: 'ClamAV signature lookup, entropy checks & suspicious executable payload analysis.', icon: Lock, tag: 'Payload Defense' },
  { title: 'Social Engineering', desc: 'LLM explanation engine mapping tactics directly to MITRE ATT&CK taxonomy.', icon: Terminal, tag: 'XAI Framework' },
];

const threatSources = [
  { name: 'VirusTotal v3', status: 'Connected', latency: '42ms' },
  { name: 'Google Safe Browsing', status: 'Connected', latency: '18ms' },
  { name: 'OpenPhish Live Feed', status: 'Connected', latency: '65ms' },
  { name: 'WHOIS Domain Registry', status: 'Connected', latency: '110ms' },
  { name: 'AbuseIPDB Reputation', status: 'Connected', latency: '35ms' },
  { name: 'MITRE ATT&CK Matrix', status: 'Mapped', latency: '0ms' },
];

const faqs = [
  {
    q: 'How does the Bayesian Evidence Fusion Engine work?',
    a: 'Rather than relying on a single neural network, DeepDetect fuses outputs from 11 specialized AI detectors (ELA, face boundary models, SpeechBrain, PaddleOCR, ClamAV, WHOIS, Threat Intel) into a weighted consensus score.'
  },
  {
    q: 'Can DeepDetect operate offline during hackathon or air-gapped deployments?',
    a: 'Yes! DeepDetect features fallback offline heuristic engines for spectral analysis, EXIF metadata, rule-based NLP, and signature checks when external threat intel APIs are offline.'
  },
  {
    q: 'What report export formats are supported?',
    a: 'Forensic reports can be exported in executive PDF format, raw data JSON, or tabular CSV with cryptographic SHA-256 chain of custody verification.'
  }
];

export default function Home() {
  const [openFaq, setOpenFaq] = React.useState<number | null>(0);

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100 selection:bg-blue-600 selection:text-white">
      <Navbar />

      {/* Hero Section */}
      <section className="relative overflow-hidden pt-12 pb-24 border-b border-white/10 cyber-grid">
        <div className="absolute inset-0 bg-gradient-to-b from-blue-900/10 via-transparent to-black/60 pointer-events-none" />

        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 relative z-10">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
            {/* Hero Left Content */}
            <div className="lg:col-span-7 space-y-8">
              <div className="inline-flex items-center gap-2 rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-1.5 text-xs font-semibold text-cyan-300 shadow-xl">
                <Sparkles className="h-4 w-4 text-cyan-400" />
                <span>Smart India Hackathon 2026 Enterprise Candidate</span>
              </div>

              <div className="space-y-4">
                <h1 className="text-4xl sm:text-6xl font-extrabold tracking-tight leading-[1.08] text-white">
                  Explainable AI Security for
                  <span className="block bg-gradient-to-r from-cyan-400 via-blue-400 to-indigo-300 bg-clip-text text-transparent">
                    Multi-Modal Threat Defense.
                  </span>
                </h1>
                <p className="text-base sm:text-lg text-slate-300 leading-relaxed max-w-2xl">
                  Unified enterprise forensic platform detecting Image & Video Deepfakes, Voice Cloning, Fake Documents,
                  Scam Messages, Phishing URLs, Fake QR Codes, Malware, and Social Engineering with Bayesian XAI evidence fusion.
                </p>
              </div>

              <div className="flex flex-col sm:flex-row gap-4 pt-2">
                <Link
                  href="/scan"
                  className="inline-flex items-center justify-center gap-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 px-7 py-3.5 text-sm font-bold text-white shadow-xl shadow-blue-600/30 transition-all hover:scale-[1.02]"
                >
                  <Zap className="h-4 w-4 text-cyan-300" />
                  Launch Security Console
                  <ArrowRight className="h-4 w-4" />
                </Link>

                <Link
                  href="/dashboard"
                  className="inline-flex items-center justify-center gap-2 rounded-xl border border-white/10 bg-white/[0.04] hover:bg-white/[0.08] px-6 py-3.5 text-sm font-semibold text-slate-200 transition-all hover:border-cyan-400/40"
                >
                  <Activity className="h-4 w-4 text-cyan-400" />
                  View Dashboard
                </Link>

                <Link
                  href="/admin"
                  className="inline-flex items-center justify-center gap-2 rounded-xl border border-white/10 bg-white/[0.02] hover:bg-white/[0.06] px-5 py-3.5 text-sm font-mono text-slate-400 hover:text-white transition-all"
                >
                  <Terminal className="h-4 w-4 text-slate-400" />
                  Admin Controls
                </Link>
              </div>

              {/* Key Trust Signals */}
              <div className="pt-6 border-t border-white/10 grid grid-cols-3 gap-4 text-xs font-mono">
                <div>
                  <p className="text-slate-500">ACCURACY</p>
                  <p className="text-slate-200 font-bold text-sm">99.4% Fused Consensus</p>
                </div>
                <div>
                  <p className="text-slate-500">MODALITIES</p>
                  <p className="text-slate-200 font-bold text-sm">9 Core Threat Types</p>
                </div>
                <div>
                  <p className="text-slate-500">CHAIN OF CUSTODY</p>
                  <p className="text-cyan-400 font-bold text-sm">SHA-256 Tamper Proof</p>
                </div>
              </div>
            </div>

            {/* Hero Right Visual Preview Card */}
            <div className="lg:col-span-5">
              <div className="rounded-2xl border border-white/15 bg-[#0c1220]/90 p-5 shadow-2xl space-y-5 backdrop-blur-xl relative">
                <div className="flex items-center justify-between border-b border-white/10 pb-4">
                  <div className="flex items-center gap-3">
                    <div className="p-2.5 rounded-xl bg-blue-600/20 text-cyan-300 border border-blue-500/30">
                      <ShieldCheck className="h-6 w-6" />
                    </div>
                    <div>
                      <p className="text-sm font-bold text-white">Live Forensic Pipeline</p>
                      <p className="text-xs text-slate-400">Bayesian Consensus & Threat Intel</p>
                    </div>
                  </div>
                  <span className="status-pill-emerald font-mono">ONLINE</span>
                </div>

                {/* Simulated Live Scan Card */}
                <div className="space-y-3 font-mono text-xs">
                  <div className="p-3 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <BrainCircuit className="h-4 w-4 text-cyan-400" />
                      <span>Face Boundary Model</span>
                    </div>
                    <span className="text-red-400 font-bold">84.5% Risk</span>
                  </div>

                  <div className="p-3 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <AudioWaveform className="h-4 w-4 text-indigo-400" />
                      <span>SpeechBrain Audio Synth</span>
                    </div>
                    <span className="text-amber-400 font-bold">62.0% Risk</span>
                  </div>

                  <div className="p-3 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <Globe className="h-4 w-4 text-emerald-400" />
                      <span>VirusTotal Threat Intel</span>
                    </div>
                    <span className="text-red-400 font-bold">FLAGGED (Phishing)</span>
                  </div>
                </div>

                <div className="rounded-xl border border-blue-500/30 bg-blue-500/10 p-4 space-y-2 text-xs">
                  <div className="flex items-center justify-between text-blue-300 font-bold">
                    <span>Fused Consensus Score</span>
                    <span className="text-base text-red-400 font-extrabold font-mono">82.4 / 100 (CRITICAL)</span>
                  </div>
                  <p className="text-slate-300 leading-snug">
                    XAI Reason: High facial boundary discontinuity aligned with suspicious WHOIS domain creation date (4 days old).
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Capabilities Section */}
      <section className="py-20 border-b border-white/10 bg-[#070c17]/60">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 space-y-12">
          <div className="text-center space-y-3 max-w-3xl mx-auto">
            <span className="text-xs font-bold uppercase tracking-widest text-cyan-400 font-mono">
              Enterprise Defense Coverage
            </span>
            <h2 className="text-3xl sm:text-4xl font-extrabold text-white">
              9 Specialized Multi-Modal AI Detection Engines
            </h2>
            <p className="text-slate-400 text-sm sm:text-base">
              Every asset uploaded is routed through domain-specific AI detectors, OCR engines, spectral signal processors, and global threat intelligence feeds.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {capabilities.map((cap) => {
              const Icon = cap.icon;
              return (
                <div
                  key={cap.title}
                  className="glass-card rounded-2xl p-6 space-y-4 hover:border-blue-500/40 transition-all group"
                >
                  <div className="flex items-center justify-between">
                    <div className="p-3 rounded-xl bg-blue-600/15 text-cyan-300 border border-blue-500/25 group-hover:scale-110 transition-transform">
                      <Icon className="h-6 w-6" />
                    </div>
                    <span className="text-[10px] font-mono font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-white/5 text-slate-400 border border-white/10">
                      {cap.tag}
                    </span>
                  </div>
                  <div>
                    <h3 className="text-lg font-bold text-white group-hover:text-cyan-300 transition-colors">
                      {cap.title}
                    </h3>
                    <p className="text-xs text-slate-400 leading-relaxed mt-2">{cap.desc}</p>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Threat Intelligence & Architecture Section */}
      <section className="py-20 border-b border-white/10">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 space-y-12">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="space-y-6">
              <span className="text-xs font-bold uppercase tracking-widest text-cyan-400 font-mono">
                Threat Intelligence Integrations
              </span>
              <h2 className="text-3xl font-extrabold text-white leading-tight">
                Live IOC Indicators & Automated Reputation Queries
              </h2>
              <p className="text-slate-300 text-sm leading-relaxed">
                DeepDetect automatically cross-references URLs, embedded domains, file hashes, and QR code links against
                leading threat intelligence databases with intelligent response caching.
              </p>
              <div className="grid grid-cols-2 gap-3 font-mono text-xs">
                {threatSources.map((src) => (
                  <div key={src.name} className="p-3 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between">
                    <div>
                      <p className="font-semibold text-slate-200">{src.name}</p>
                      <p className="text-[10px] text-emerald-400">{src.status}</p>
                    </div>
                    <span className="text-[10px] text-slate-500">{src.latency}</span>
                  </div>
                ))}
              </div>
            </div>

            <div className="rounded-2xl border border-white/10 bg-[#0c1220] p-6 space-y-4">
              <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300 border-b border-white/10 pb-3 flex items-center gap-2">
                <Layers className="h-4 w-4 text-cyan-400" />
                Hot-Swappable AI Architecture (`BaseDetector`)
              </h3>
              <p className="text-xs text-slate-400 leading-relaxed">
                Every AI engine implements a standardized lifecycle interface allowing models to be updated or hot-swapped without system downtime.
              </p>
              <pre className="p-4 rounded-xl bg-slate-950 text-[11px] font-mono text-cyan-300 border border-white/10 overflow-x-auto">
{`class BaseDetector(ABC):
    async def initialize() -> bool: ...
    async def predict(input_data) -> Dict: ...
    async def health() -> Dict: ...
    async def version() -> str: ...
    async def confidence(raw_score) -> float: ...
    async def metadata() -> Dict: ...`}
              </pre>
            </div>
          </div>
        </div>
      </section>

      {/* FAQ Accordion */}
      <section className="py-20 border-b border-white/10 bg-[#070c17]/60">
        <div className="mx-auto max-w-4xl px-4 sm:px-6 lg:px-8 space-y-8">
          <div className="text-center space-y-2">
            <span className="text-xs font-bold uppercase tracking-widest text-cyan-400 font-mono">
              Frequently Asked Questions
            </span>
            <h2 className="text-3xl font-extrabold text-white">Platform Details</h2>
          </div>

          <div className="space-y-3">
            {faqs.map((faq, idx) => (
              <div
                key={faq.q}
                className="rounded-xl border border-white/10 bg-[#0c1220] overflow-hidden transition-all"
              >
                <button
                  onClick={() => setOpenFaq(openFaq === idx ? null : idx)}
                  className="w-full flex items-center justify-between p-4 text-left text-sm font-semibold text-slate-200 hover:text-white"
                >
                  <span>{faq.q}</span>
                  <ChevronDown className={`h-4 w-4 text-cyan-400 transition-transform ${openFaq === idx ? 'rotate-180' : ''}`} />
                </button>
                {openFaq === idx && (
                  <div className="p-4 pt-0 text-xs text-slate-400 leading-relaxed border-t border-white/5">
                    {faq.a}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-10 bg-[#04060c] text-slate-400 text-xs border-t border-white/10">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-5 w-5 text-cyan-400" />
            <span className="font-bold text-white">DeepDetect XAI Platform</span>
            <span>• SIH 2026 Edition</span>
          </div>
          <p>© 2026 DeepDetect AI Security. Built for Enterprise Cybersecurity & SIH Hackathon.</p>
        </div>
      </footer>
    </div>
  );
}
