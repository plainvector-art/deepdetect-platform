'use client';

import React, { useState, useEffect } from 'react';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import ThreatScoreGauge from '@/components/common/ThreatScoreGauge';
import ScanTimeline, { StepItem } from '@/components/common/ScanTimeline';
import EvidenceGraphView from '@/components/common/EvidenceGraphView';
import HeatmapViewer from '@/components/common/HeatmapViewer';
import MetadataViewer from '@/components/common/MetadataViewer';

import {
  Upload,
  Zap,
  Globe,
  QrCode,
  FileText,
  FileCode,
  ShieldCheck,
  Download,
  Copy,
  CheckCircle2,
  AlertTriangle,
  Loader2,
  RefreshCw,
  Eye,
  Sliders
} from 'lucide-react';

const initialPipelineSteps: StepItem[] = [
  { id: '1', label: 'Extracting Metadata & EXIF Tags', status: 'PENDING' },
  { id: '2', label: 'Running OCR Text Extraction', status: 'PENDING' },
  { id: '3', label: 'Analyzing Facial Discontinuities', status: 'PENDING' },
  { id: '4', label: 'Evaluating Temporal Frame Consistency', status: 'PENDING' },
  { id: '5', label: 'Executing SpeechBrain & Audio Synth Check', status: 'PENDING' },
  { id: '6', label: 'Scanning ClamAV Malware Payloads', status: 'PENDING' },
  { id: '7', label: 'Querying VirusTotal & Threat Intel Feeds', status: 'PENDING' },
  { id: '8', label: 'Synthesizing Bayesian Evidence Fusion', status: 'PENDING' },
  { id: '9', label: 'Building LLM Forensic XAI Report', status: 'PENDING' },
];

export default function ScanPage() {
  const [activeTab, setActiveTab] = useState<'FILE' | 'URL' | 'TEXT' | 'QR'>('FILE');
  const [file, setFile] = useState<File | null>(null);
  const [textInput, setTextInput] = useState('');
  const [urlInput, setUrlInput] = useState('');
  const [isScanning, setIsScanning] = useState(false);
  const [isCompleted, setIsCompleted] = useState(false);
  const [pipelineSteps, setPipelineSteps] = useState<StepItem[]>(initialPipelineSteps);
  const [copied, setCopied] = useState(false);

  // Simulated live step progress animation
  const handleStartScan = () => {
    setIsScanning(true);
    setIsCompleted(false);
    setPipelineSteps(initialPipelineSteps.map(s => ({ ...s, status: 'PENDING' })));

    let currentStep = 0;
    const interval = setInterval(() => {
      if (currentStep < initialPipelineSteps.length) {
        setPipelineSteps((prev) =>
          prev.map((step, idx) => {
            if (idx < currentStep) return { ...step, status: 'COMPLETED' };
            if (idx === currentStep) return { ...step, status: 'RUNNING' };
            return { ...step, status: 'PENDING' };
          })
        );
        currentStep++;
      } else {
        clearInterval(interval);
        setPipelineSteps((prev) => prev.map((step) => ({ ...step, status: 'COMPLETED' })));
        setIsScanning(false);
        setIsCompleted(true);
      }
    }, 450);
  };

  const handleCopyReport = () => {
    navigator.clipboard.writeText(
      `DEEPDETECT FORENSIC REPORT\nScan ID: scn-9021\nRisk Score: 84.5/100 (CRITICAL)\nSummary: Facial boundary discontinuity aligned with high-frequency ELA discrepancy.`
    );
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          {/* Header */}
          <div className="border-b border-white/10 pb-5">
            <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
              Multi-Modal Forensic Security Scanner
            </h1>
            <p className="text-xs text-slate-400 mt-1">
              Submit images, videos, audio clips, documents, URLs, QR code links, or raw text for XAI evidence analysis.
            </p>
          </div>

          {/* Scanner Input Container */}
          <div className="glass-card p-6 rounded-2xl space-y-6">
            {/* Input Modality Tabs */}
            <div className="flex flex-wrap items-center gap-2 border-b border-white/10 pb-4">
              <button
                onClick={() => setActiveTab('FILE')}
                className={`flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all ${
                  activeTab === 'FILE' ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/30' : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                <Upload className="h-4 w-4" />
                <span>Media & Document File</span>
              </button>

              <button
                onClick={() => setActiveTab('URL')}
                className={`flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all ${
                  activeTab === 'URL' ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/30' : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                <Globe className="h-4 w-4" />
                <span>Phishing URL</span>
              </button>

              <button
                onClick={() => setActiveTab('TEXT')}
                className={`flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all ${
                  activeTab === 'TEXT' ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/30' : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                <FileText className="h-4 w-4" />
                <span>Scam Text Message</span>
              </button>

              <button
                onClick={() => setActiveTab('QR')}
                className={`flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all ${
                  activeTab === 'QR' ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/30' : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                <QrCode className="h-4 w-4" />
                <span>Fake QR Code</span>
              </button>
            </div>

            {/* Tab Specific Content */}
            {activeTab === 'FILE' && (
              <div
                onDragOver={(e) => e.preventDefault()}
                onDrop={(e) => {
                  e.preventDefault();
                  if (e.dataTransfer.files?.[0]) setFile(e.dataTransfer.files[0]);
                }}
                className="border-2 border-dashed border-white/15 hover:border-cyan-400/50 rounded-2xl p-10 flex flex-col items-center justify-center text-center space-y-3 bg-white/[0.01] hover:bg-white/[0.03] transition-all cursor-pointer group"
              >
                <div className="p-4 rounded-full bg-blue-600/10 text-cyan-400 border border-blue-500/20 group-hover:scale-110 transition-transform">
                  <Upload className="h-8 w-8" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-slate-200">
                    {file ? file.name : 'Drag & Drop Forensic Asset Here'}
                  </p>
                  <p className="text-xs text-slate-400 mt-1">
                    Supports JPG, PNG, MP4, WAV, MP3, PDF, DOCX (Max 50MB)
                  </p>
                </div>
                <input
                  type="file"
                  onChange={(e) => e.target.files?.[0] && setFile(e.target.files[0])}
                  className="hidden"
                  id="file-upload"
                />
                <label
                  htmlFor="file-upload"
                  className="px-4 py-2 rounded-lg bg-white/10 hover:bg-white/20 text-xs font-semibold text-white cursor-pointer transition-colors"
                >
                  Browse Computer
                </label>
              </div>
            )}

            {activeTab === 'URL' && (
              <div className="space-y-3">
                <label className="text-xs font-semibold text-slate-300">Enter Suspicious URL or Domain Name</label>
                <div className="flex items-center gap-3">
                  <input
                    type="url"
                    placeholder="https://auth-secure-bank-login.xyz"
                    value={urlInput}
                    onChange={(e) => setUrlInput(e.target.value)}
                    className="flex-1 px-4 py-3 rounded-xl border border-white/10 bg-slate-950 text-xs font-mono text-white focus:outline-none focus:border-cyan-400"
                  />
                </div>
              </div>
            )}

            {activeTab === 'TEXT' && (
              <div className="space-y-3">
                <label className="text-xs font-semibold text-slate-300">Paste SMS, Email Header, or Scam Message</label>
                <textarea
                  rows={4}
                  placeholder="URGENT: Your account has been locked. Verify identity immediately at..."
                  value={textInput}
                  onChange={(e) => setTextInput(e.target.value)}
                  className="w-full p-4 rounded-xl border border-white/10 bg-slate-950 text-xs font-mono text-white focus:outline-none focus:border-cyan-400"
                />
              </div>
            )}

            {activeTab === 'QR' && (
              <div className="space-y-3">
                <label className="text-xs font-semibold text-slate-300">Upload QR Image or Paste Scanned Payload</label>
                <input
                  type="text"
                  placeholder="https://pay-invoice-verify.kim/qr-gateway"
                  className="w-full px-4 py-3 rounded-xl border border-white/10 bg-slate-950 text-xs font-mono text-white focus:outline-none focus:border-cyan-400"
                />
              </div>
            )}

            {/* Launch Scan Action */}
            <div className="flex justify-end border-t border-white/10 pt-4">
              <button
                onClick={handleStartScan}
                disabled={isScanning}
                className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-xs font-bold text-white shadow-xl shadow-blue-600/30 transition-all"
              >
                {isScanning ? (
                  <>
                    <Loader2 className="h-4 w-4 animate-spin text-cyan-300" />
                    <span>Executing Forensic Engines...</span>
                  </>
                ) : (
                  <>
                    <Zap className="h-4 w-4 text-cyan-300" />
                    <span>Analyze Asset Now</span>
                  </>
                )}
              </button>
            </div>
          </div>

          {/* Live Step Progress Timeline */}
          {(isScanning || isCompleted) && (
            <ScanTimeline steps={pipelineSteps} />
          )}

          {/* Results Dashboard */}
          {isCompleted && (
            <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
              {/* Report Header Bar */}
              <div className="glass-card p-6 rounded-2xl flex flex-col md:flex-row md:items-center justify-between gap-6 border-l-4 border-l-red-500">
                <div className="flex items-center gap-6">
                  <ThreatScoreGauge score={84.5} riskLevel="CRITICAL" size={120} />
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="text-lg font-extrabold text-white font-mono">SCAN-9021-REPORT</span>
                      <span className="status-pill-red">HIGH SYNTHETIC RISK</span>
                    </div>
                    <p className="text-xs text-slate-300 mt-1 max-w-xl">
                      XAI Consensus: Multi-modal fusion identified deepfake facial boundary discontinuity combined with high Error Level Analysis (ELA) compression anomalies.
                    </p>
                    <div className="flex items-center gap-4 text-[10px] font-mono text-slate-400 mt-2">
                      <span>SHA-256: e3b0c442...855</span>
                      <span>Handler: DeepDetect XAI Engine</span>
                    </div>
                  </div>
                </div>

                <div className="flex items-center gap-3">
                  <button
                    onClick={handleCopyReport}
                    className="flex items-center gap-1.5 px-3 py-2 rounded-lg border border-white/10 bg-white/5 hover:bg-white/10 text-xs font-mono text-slate-200 transition-colors"
                  >
                    {copied ? <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5 text-cyan-400" />}
                    <span>{copied ? 'Copied!' : 'Copy Summary'}</span>
                  </button>

                  <button
                    onClick={() => window.print()}
                    className="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-500 text-xs font-bold text-white transition-all shadow-lg shadow-blue-600/20"
                  >
                    <Download className="h-3.5 w-3.5" />
                    <span>Export PDF Report</span>
                  </button>
                </div>
              </div>

              {/* Evidence Visualizers */}
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <HeatmapViewer discrepancyScore={78.4} />
                <EvidenceGraphView />
              </div>

              {/* Metadata Inspector */}
              <MetadataViewer />
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
