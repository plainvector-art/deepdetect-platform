'use client';

import React, { useState } from 'react';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import {
  Terminal,
  Cpu,
  Users,
  Shield,
  Activity,
  Layers,
  FileCode,
  Key,
  Radio,
  Sliders,
  CheckCircle2,
  AlertTriangle,
  RefreshCw
} from 'lucide-react';

const mockDetectors = [
  { name: 'PyDeepFakeDet Face Engine', version: 'v2.4.1', status: 'HEALTHY', latency: '142ms', accuracy: '99.4%' },
  { name: 'Specula FFT & ELA Engine', version: 'v1.8.0', status: 'HEALTHY', latency: '38ms', accuracy: '98.1%' },
  { name: 'SpeechBrain Synthetic Voice', version: 'v0.5.15', status: 'HEALTHY', latency: '210ms', accuracy: '97.6%' },
  { name: 'PaddleOCR Tamper Check', version: 'v2.7.0', status: 'HEALTHY', latency: '95ms', accuracy: '98.9%' },
  { name: 'ClamAV Malware Payload', version: 'v1.0.4', status: 'HEALTHY', latency: '12ms', accuracy: '100.0%' },
  { name: 'VirusTotal Threat Intel', version: 'API-v3', status: 'HEALTHY', latency: '85ms', accuracy: '99.9%' },
];

const mockWorkers = [
  { id: 'worker-cpu-01', status: 'BUSY', task: 'Deepfake face matrix scan', processed: 1420 },
  { id: 'worker-gpu-01', status: 'IDLE', task: 'None', processed: 3890 },
  { id: 'worker-threat-01', status: 'BUSY', task: 'WHOIS & VirusTotal queue', processed: 8420 },
];

const mockAuditLogs = [
  { id: 'log-101', action: 'SCAN_COMPLETED', user: 'admin@deepdetect.io', ip: '192.168.1.10', status: 'SUCCESS', time: '2 mins ago' },
  { id: 'log-102', action: 'THREAT_INTEL_CACHE_REFRESH', user: 'SYSTEM_WORKER', ip: '127.0.0.1', status: 'SUCCESS', time: '5 mins ago' },
  { id: 'log-103', action: 'MODEL_HOTSWAP_VERIFY', user: 'lead_engineer', ip: '10.0.4.15', status: 'SUCCESS', time: '12 mins ago' },
];

export default function AdminPage() {
  const [activeTab, setActiveTab] = useState<'HEALTH' | 'MODELS' | 'WORKERS' | 'LOGS' | 'FLAGS'>('HEALTH');
  const [flags, setFlags] = useState({
    enable_gpu_acceleration: true,
    enable_live_threat_intel: true,
    enable_chain_of_custody_signing: true,
    enable_bayesian_evidence_fusion: true,
  });

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          {/* Header */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/10 pb-5">
            <div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
                <Terminal className="h-7 w-7 text-cyan-400" />
                Enterprise Operations & Admin Panel
              </h1>
              <p className="text-xs text-slate-400 mt-1">
                Monitor AI model engine health, worker queues, audit logs, and operational feature flags.
              </p>
            </div>

            <div className="flex items-center gap-2 font-mono text-xs">
              <span className="status-pill-emerald font-bold">SYSTEM STATUS: OPTIMAL</span>
            </div>
          </div>

          {/* Navigation Tabs */}
          <div className="flex items-center gap-2 border-b border-white/10 pb-4 overflow-x-auto">
            {(['HEALTH', 'MODELS', 'WORKERS', 'LOGS', 'FLAGS'] as const).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`px-4 py-2 rounded-xl text-xs font-semibold font-mono transition-all ${
                  activeTab === tab
                    ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/30'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                {tab === 'HEALTH' && 'System Health'}
                {tab === 'MODELS' && 'AI Model Registry'}
                {tab === 'WORKERS' && 'Worker Queue'}
                {tab === 'LOGS' && 'Audit Logs'}
                {tab === 'FLAGS' && 'Feature Flags'}
              </button>
            ))}
          </div>

          {/* Tab Content */}
          {activeTab === 'HEALTH' && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <div className="glass-card p-5 rounded-2xl space-y-2">
                  <span className="text-xs text-slate-400 font-mono">CPU Cluster Load</span>
                  <p className="text-3xl font-extrabold text-cyan-300 font-mono">18.4%</p>
                  <p className="text-[11px] text-emerald-400 font-mono">8 Cores Active</p>
                </div>

                <div className="glass-card p-5 rounded-2xl space-y-2">
                  <span className="text-xs text-slate-400 font-mono">GPU VRAM Memory</span>
                  <p className="text-3xl font-extrabold text-blue-400 font-mono">4.2 / 16 GB</p>
                  <p className="text-[11px] text-slate-400 font-mono">PyTorch CUDA Online</p>
                </div>

                <div className="glass-card p-5 rounded-2xl space-y-2">
                  <span className="text-xs text-slate-400 font-mono">API Rate Limit Pool</span>
                  <p className="text-3xl font-extrabold text-emerald-400 font-mono">9,840 / 10k</p>
                  <p className="text-[11px] text-slate-400 font-mono">Quota Normal</p>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'MODELS' && (
            <div className="glass-card p-6 rounded-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-white/10 pb-4">
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300">
                  AI Model Registry & BaseDetector Interface Status
                </h3>
                <button className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-blue-600/20 text-cyan-300 border border-blue-500/30 text-xs font-mono">
                  <RefreshCw className="h-3.5 w-3.5" />
                  <span>Verify Health Checks</span>
                </button>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs font-mono">
                  <thead className="border-b border-white/10 text-slate-500 uppercase text-[10px]">
                    <tr>
                      <th className="pb-3">Engine Name</th>
                      <th className="pb-3">Version</th>
                      <th className="pb-3">Status</th>
                      <th className="pb-3">Inference Latency</th>
                      <th className="pb-3">Benchmark Accuracy</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-white/5">
                    {mockDetectors.map((eng) => (
                      <tr key={eng.name} className="hover:bg-white/[0.04] transition-colors">
                        <td className="py-3 font-semibold text-slate-200">{eng.name}</td>
                        <td className="py-3 text-cyan-400">{eng.version}</td>
                        <td className="py-3">
                          <span className="status-pill-emerald">{eng.status}</span>
                        </td>
                        <td className="py-3 text-slate-400">{eng.latency}</td>
                        <td className="py-3 font-bold text-emerald-400">{eng.accuracy}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {activeTab === 'WORKERS' && (
            <div className="glass-card p-6 rounded-2xl space-y-4">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 border-b border-white/10 pb-3">
                Celery & Async Worker Queue Status
              </h3>
              <div className="space-y-3">
                {mockWorkers.map((w) => (
                  <div key={w.id} className="p-4 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between text-xs font-mono">
                    <div className="flex items-center gap-3">
                      <Cpu className="h-5 w-5 text-cyan-400" />
                      <div>
                        <p className="font-bold text-slate-200">{w.id}</p>
                        <p className="text-slate-400 text-[11px]">Current Task: {w.task}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-4">
                      <span className="text-slate-400">Total Jobs: {w.processed}</span>
                      <span className={w.status === 'BUSY' ? 'status-pill-amber' : 'status-pill-blue'}>
                        {w.status}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === 'LOGS' && (
            <div className="glass-card p-6 rounded-2xl space-y-4">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 border-b border-white/10 pb-3">
                System Audit & Security Logs
              </h3>
              <div className="space-y-2 font-mono text-xs">
                {mockAuditLogs.map((log) => (
                  <div key={log.id} className="p-3 rounded-lg border border-white/5 bg-white/[0.02] flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <span className="text-cyan-400 font-bold">{log.id}</span>
                      <span className="text-slate-200 font-semibold">{log.action}</span>
                      <span className="text-slate-500">by {log.user} ({log.ip})</span>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="text-emerald-400 font-bold">{log.status}</span>
                      <span className="text-slate-500">{log.time}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === 'FLAGS' && (
            <div className="glass-card p-6 rounded-2xl space-y-4">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 border-b border-white/10 pb-3">
                Operational Feature Flags
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs font-mono">
                {Object.entries(flags).map(([key, val]) => (
                  <div key={key} className="p-4 rounded-xl border border-white/10 bg-white/[0.02] flex items-center justify-between">
                    <div>
                      <p className="font-bold text-slate-200">{key.replace(/_/g, ' ').toUpperCase()}</p>
                      <p className="text-[10px] text-slate-400">Controls runtime execution pipeline</p>
                    </div>
                    <button
                      onClick={() => setFlags(prev => ({ ...prev, [key]: !val }))}
                      className={`px-3 py-1.5 rounded text-xs font-bold border transition-colors ${
                        val ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40' : 'bg-red-500/20 text-red-300 border-red-500/40'
                      }`}
                    >
                      {val ? 'ENABLED' : 'DISABLED'}
                    </button>
                  </div>
                ))}
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
