'use client';

import React from 'react';
import Link from 'next/link';
import { useParams } from 'next/navigation';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import ThreatScoreGauge from '@/components/common/ThreatScoreGauge';
import EvidenceGraphView from '@/components/common/EvidenceGraphView';
import HeatmapViewer from '@/components/common/HeatmapViewer';
import MetadataViewer from '@/components/common/MetadataViewer';
import { ArrowLeft, Download, ShieldCheck, FileText, AlertTriangle, CheckCircle2, Lock, Copy } from 'lucide-react';

export default function ReportDetailPage() {
  const params = useParams();
  const reportId = (params?.id as string) || 'scn-9021';
  const [copied, setCopied] = React.useState(false);

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          {/* Top Bar */}
          <div className="flex items-center justify-between border-b border-white/10 pb-4">
            <Link
              href="/reports"
              className="inline-flex items-center gap-2 text-xs font-mono text-slate-400 hover:text-white transition-colors"
            >
              <ArrowLeft className="h-4 w-4" />
              <span>Back to Reports</span>
            </Link>

            <div className="flex items-center gap-3">
              <button
                onClick={() => {
                  navigator.clipboard.writeText(window.location.href);
                  setCopied(true);
                  setTimeout(() => setCopied(false), 2000);
                }}
                className="flex items-center gap-1.5 px-3 py-2 rounded-lg border border-white/10 bg-white/5 text-xs font-mono text-slate-300 hover:text-white"
              >
                <Copy className="h-3.5 w-3.5 text-cyan-400" />
                <span>{copied ? 'Link Copied' : 'Share Link'}</span>
              </button>

              <button
                onClick={() => window.print()}
                className="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-500 text-xs font-bold text-white shadow-lg shadow-blue-600/20"
              >
                <Download className="h-3.5 w-3.5" />
                <span>Export PDF</span>
              </button>
            </div>
          </div>

          {/* Forensic Header Summary */}
          <div className="glass-card p-6 rounded-2xl border-l-4 border-l-red-500 space-y-6">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-6">
              <div className="flex items-center gap-6">
                <ThreatScoreGauge score={94.2} riskLevel="CRITICAL" size={130} />
                <div>
                  <span className="text-xs font-mono text-cyan-400 font-bold uppercase tracking-widest">
                    EXECUTIVE XAI REPORT • {reportId}
                  </span>
                  <h1 className="text-xl sm:text-2xl font-extrabold text-white mt-1">
                    Synthetic Voice Clone & Financial Scam Payload
                  </h1>
                  <p className="text-xs text-slate-300 mt-2 max-w-2xl leading-relaxed">
                    Audio spectral footprint matches neural speech synthesis models (SpeechBrain). The transcribed payload matches urgency-based executive impersonation scam tactics.
                  </p>
                </div>
              </div>

              {/* Chain of Custody Stamp */}
              <div className="p-4 rounded-xl border border-cyan-500/30 bg-cyan-500/10 space-y-1 font-mono text-xs text-cyan-300">
                <div className="flex items-center gap-1.5 font-bold">
                  <Lock className="h-4 w-4" />
                  <span>Chain of Custody Verified</span>
                </div>
                <p className="text-[10px] text-slate-400">SHA256: e3b0c442...855</p>
                <p className="text-[10px] text-emerald-400">Status: Tamper-Proof Lock</p>
              </div>
            </div>
          </div>

          {/* Key Findings & Recommendations */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <div className="lg:col-span-7 glass-card p-6 rounded-2xl space-y-4">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-2 border-b border-white/10 pb-3">
                <ShieldCheck className="h-4 w-4 text-cyan-400" />
                XAI Key Forensic Reasons & Cues
              </h3>
              <ul className="space-y-2.5 text-xs text-slate-300">
                <li className="flex items-start gap-2.5 p-2.5 rounded-lg border border-red-500/20 bg-red-500/10">
                  <AlertTriangle className="h-4 w-4 text-red-400 shrink-0 mt-0.5" />
                  <span>Audio spectral distribution exhibits neural vocoder phase artifacts characteristic of voice cloning.</span>
                </li>
                <li className="flex items-start gap-2.5 p-2.5 rounded-lg border border-amber-500/20 bg-amber-500/10">
                  <AlertTriangle className="h-4 w-4 text-amber-400 shrink-0 mt-0.5" />
                  <span>Speech-to-text transcript contains executive coercion keywords ("wire transfer immediately").</span>
                </li>
                <li className="flex items-start gap-2.5 p-2.5 rounded-lg border border-white/10 bg-white/[0.02]">
                  <CheckCircle2 className="h-4 w-4 text-cyan-400 shrink-0 mt-0.5" />
                  <span>VirusTotal lookup confirmed caller domain is flagged in 8 global phishing blacklists.</span>
                </li>
              </ul>
            </div>

            <div className="lg:col-span-5 glass-card p-6 rounded-2xl space-y-4">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 border-b border-white/10 pb-3">
                MITRE ATT&CK Mitigation Steps
              </h3>
              <div className="space-y-3 text-xs">
                <div className="p-3 rounded-lg border border-white/10 bg-white/[0.02]">
                  <p className="font-bold text-cyan-300">1. Block Source Domain & Caller ID</p>
                  <p className="text-[11px] text-slate-400 mt-0.5">T1566 - Impersonation via Voice Synthesizer</p>
                </div>
                <div className="p-3 rounded-lg border border-white/10 bg-white/[0.02]">
                  <p className="font-bold text-cyan-300">2. Require Dual-Channel Out-of-Band Auth</p>
                  <p className="text-[11px] text-slate-400 mt-0.5">Verify wire transfer authorization via secondary key.</p>
                </div>
              </div>
            </div>
          </div>

          {/* Visual Evidence Section */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <EvidenceGraphView />
            <HeatmapViewer discrepancyScore={84.2} />
          </div>

          <MetadataViewer />
        </main>
      </div>
    </div>
  );
}
