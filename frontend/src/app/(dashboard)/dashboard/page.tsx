'use client';

import React from 'react';
import Link from 'next/link';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import ThreatScoreGauge from '@/components/common/ThreatScoreGauge';
import ThreatFeedWidget from '@/components/common/ThreatFeedWidget';
import {
  ShieldAlert,
  Activity,
  Zap,
  CheckCircle2,
  Clock,
  ArrowUpRight,
  TrendingUp,
  BrainCircuit,
  Filter,
  FileText,
  Search
} from 'lucide-react';

import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  PieChart,
  Pie,
  Cell
} from 'recharts';

const scanTrendData = [
  { time: '00:00', total: 12, critical: 2 },
  { time: '04:00', total: 18, critical: 4 },
  { time: '08:00', total: 45, critical: 9 },
  { time: '12:00', total: 68, critical: 14 },
  { time: '16:00', total: 95, critical: 21 },
  { time: '20:00', total: 54, critical: 11 },
  { time: '23:59', total: 32, critical: 6 },
];

const riskDistributionData = [
  { name: 'Low Risk', value: 58, color: '#10b981' },
  { name: 'Medium Risk', value: 24, color: '#3b82f6' },
  { name: 'High Risk', value: 12, color: '#f59e0b' },
  { name: 'Critical', value: 6, color: '#ef4444' },
];

const recentScans = [
  { id: 'scn-9021', name: 'ceo_voice_memo_urgent.wav', type: 'AUDIO', score: 94.2, risk: 'CRITICAL', status: 'COMPLETED', date: '5 mins ago' },
  { id: 'scn-9020', name: 'id_verification_card.jpg', type: 'IMAGE', score: 28.5, risk: 'LOW', status: 'COMPLETED', date: '18 mins ago' },
  { id: 'scn-9019', name: 'invoice_transfer_scam.txt', type: 'TEXT', score: 88.0, risk: 'HIGH', status: 'COMPLETED', date: '35 mins ago' },
  { id: 'scn-9018', name: 'http://secure-login-bank-auth.xyz', type: 'URL', score: 96.0, risk: 'CRITICAL', status: 'COMPLETED', date: '1 hour ago' },
  { id: 'scn-9017', name: 'contract_amendment_v2.pdf', type: 'DOCUMENT', score: 14.0, risk: 'LOW', status: 'COMPLETED', date: '2 hours ago' },
];

const detectorHealth = [
  { name: 'PyDeepFakeDet Face Model', status: 'HEALTHY', load: '14%' },
  { name: 'Specula ELA & FFT Engine', status: 'HEALTHY', load: '8%' },
  { name: 'SpeechBrain Audio Synth', status: 'HEALTHY', load: '22%' },
  { name: 'PaddleOCR Tamper Check', status: 'HEALTHY', load: '11%' },
  { name: 'VirusTotal Threat Intel', status: 'HEALTHY', load: '35%' },
  { name: 'ClamAV Malware Payload', status: 'HEALTHY', load: '4%' },
];

export default function DashboardPage() {
  const [filterRisk, setFilterRisk] = React.useState<string>('ALL');

  const filteredScans = recentScans.filter((s) => filterRisk === 'ALL' || s.risk === filterRisk);

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          {/* Header Bar */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/10 pb-5">
            <div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
                Forensic Command Console
              </h1>
              <p className="text-xs text-slate-400 mt-1">
                Real-time security analytics, multi-modal scan telemetry, and live threat intelligence feed.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <Link
                href="/scan"
                className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-xs font-bold text-white shadow-lg shadow-blue-600/30 transition-all"
              >
                <Zap className="h-4 w-4 text-cyan-300" />
                Launch New Scan
              </Link>
            </div>
          </div>

          {/* Top Stat Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="glass-card p-5 rounded-2xl space-y-2">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span>Total Scans Analyzed</span>
                <Activity className="h-4 w-4 text-cyan-400" />
              </div>
              <p className="text-3xl font-extrabold text-white font-mono">1,482</p>
              <div className="flex items-center gap-1.5 text-[11px] text-emerald-400 font-mono">
                <TrendingUp className="h-3.5 w-3.5" />
                <span>+14.2% from yesterday</span>
              </div>
            </div>

            <div className="glass-card p-5 rounded-2xl space-y-2">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span>Critical Threat Detections</span>
                <ShieldAlert className="h-4 w-4 text-red-400" />
              </div>
              <p className="text-3xl font-extrabold text-red-400 font-mono">184</p>
              <p className="text-[11px] text-slate-400 font-mono">12.4% Overall Threat Index</p>
            </div>

            <div className="glass-card p-5 rounded-2xl space-y-2">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span>Avg Engine Response Time</span>
                <Clock className="h-4 w-4 text-indigo-400" />
              </div>
              <p className="text-3xl font-extrabold text-white font-mono">142 ms</p>
              <p className="text-[11px] text-emerald-400 font-mono">11 AI Engines Parallel</p>
            </div>

            <div className="glass-card p-5 rounded-2xl space-y-2">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span>Bayesian Consensus Level</span>
                <CheckCircle2 className="h-4 w-4 text-emerald-400" />
              </div>
              <p className="text-3xl font-extrabold text-cyan-300 font-mono">99.4%</p>
              <p className="text-[11px] text-slate-400 font-mono">XAI Evidence Fused</p>
            </div>
          </div>

          {/* Charts Row */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* Scan Volume Timeline */}
            <div className="lg:col-span-8 glass-card p-5 rounded-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-white/10 pb-3">
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-2">
                  <Activity className="h-4 w-4 text-cyan-400" />
                  24-Hour Scan Activity & Critical Detections
                </h3>
                <span className="text-[10px] font-mono text-slate-400">Live Telemetry</span>
              </div>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={scanTrendData}>
                    <defs>
                      <linearGradient id="colorTotal" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.4} />
                        <stop offset="95%" stopColor="#3b82f6" stopOpacity={0} />
                      </linearGradient>
                      <linearGradient id="colorCritical" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#ef4444" stopOpacity={0.4} />
                        <stop offset="95%" stopColor="#ef4444" stopOpacity={0} />
                      </linearGradient>
                    </defs>
                    <XAxis dataKey="time" stroke="#64748b" fontSize={11} tickLine={false} />
                    <YAxis stroke="#64748b" fontSize={11} tickLine={false} />
                    <Tooltip contentStyle={{ backgroundColor: '#0c1220', borderColor: 'rgba(255,255,255,0.1)', borderRadius: '8px', fontSize: '12px' }} />
                    <Area type="monotone" dataKey="total" stroke="#3b82f6" fillOpacity={1} fill="url(#colorTotal)" name="Total Scans" />
                    <Area type="monotone" dataKey="critical" stroke="#ef4444" fillOpacity={1} fill="url(#colorCritical)" name="Critical Threats" />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Risk Level Distribution Donut */}
            <div className="lg:col-span-4 glass-card p-5 rounded-2xl space-y-4 flex flex-col justify-between">
              <div className="flex items-center justify-between border-b border-white/10 pb-3">
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300">
                  Risk Category Breakdown
                </h3>
              </div>
              <div className="h-48 w-full relative flex items-center justify-center">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie data={riskDistributionData} innerRadius={55} outerRadius={75} paddingAngle={4} dataKey="value">
                      {riskDistributionData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip contentStyle={{ backgroundColor: '#0c1220', borderColor: 'rgba(255,255,255,0.1)', fontSize: '12px' }} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div className="grid grid-cols-2 gap-2 text-xs font-mono border-t border-white/10 pt-3">
                {riskDistributionData.map((item) => (
                  <div key={item.name} className="flex items-center gap-2">
                    <span className="h-2.5 w-2.5 rounded-full" style={{ backgroundColor: item.color }} />
                    <span className="text-slate-400">{item.name}:</span>
                    <span className="font-bold text-slate-200">{item.value}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Detector Health Grid & Threat Feed */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <div className="lg:col-span-6 space-y-4">
              <ThreatFeedWidget />
            </div>

            {/* AI Engine Status Grid */}
            <div className="lg:col-span-6 glass-card p-5 rounded-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-white/10 pb-3">
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-2">
                  <BrainCircuit className="h-4 w-4 text-cyan-400" />
                  AI Engine Registry & Health Monitor
                </h3>
                <span className="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/20">
                  100% Operational
                </span>
              </div>
              <div className="space-y-2.5">
                {detectorHealth.map((eng) => (
                  <div key={eng.name} className="flex items-center justify-between p-3 rounded-lg border border-white/5 bg-white/[0.02] text-xs">
                    <div className="flex items-center gap-2">
                      <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse"></span>
                      <span className="font-semibold text-slate-200">{eng.name}</span>
                    </div>
                    <div className="flex items-center gap-3 font-mono">
                      <span className="text-slate-500 text-[11px]">Load: {eng.load}</span>
                      <span className="status-pill-emerald">{eng.status}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Recent Scans Table */}
          <div className="glass-card p-5 rounded-2xl space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/10 pb-4">
              <div>
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-300">
                  Recent Forensic Audits & Reports
                </h3>
                <p className="text-[11px] text-slate-400">Click any row to open the complete XAI forensic report.</p>
              </div>

              {/* Filter Buttons */}
              <div className="flex items-center gap-1 bg-slate-900/80 p-1 rounded-lg border border-white/10 text-xs">
                {['ALL', 'CRITICAL', 'HIGH', 'LOW'].map((risk) => (
                  <button
                    key={risk}
                    onClick={() => setFilterRisk(risk)}
                    className={`px-3 py-1 rounded font-mono font-semibold transition-colors ${
                      filterRisk === risk ? 'bg-blue-600 text-white' : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {risk}
                  </button>
                ))}
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono">
                <thead className="border-b border-white/10 text-slate-500 uppercase text-[10px]">
                  <tr>
                    <th className="pb-3 font-semibold">Scan ID</th>
                    <th className="pb-3 font-semibold">Asset Name</th>
                    <th className="pb-3 font-semibold">Asset Type</th>
                    <th className="pb-3 font-semibold">Risk Score</th>
                    <th className="pb-3 font-semibold">Risk Level</th>
                    <th className="pb-3 font-semibold">Timestamp</th>
                    <th className="pb-3 font-semibold text-right">Report</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {filteredScans.map((scan) => (
                    <tr key={scan.id} className="hover:bg-white/[0.04] transition-colors group">
                      <td className="py-3 text-cyan-400 font-bold">{scan.id}</td>
                      <td className="py-3 font-semibold text-slate-200 truncate max-w-[200px]">{scan.name}</td>
                      <td className="py-3 text-slate-400">{scan.type}</td>
                      <td className="py-3 font-bold">{scan.score}%</td>
                      <td className="py-3">
                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold border ${
                          scan.risk === 'CRITICAL' ? 'bg-red-500/10 text-red-400 border-red-500/30' :
                          scan.risk === 'HIGH' ? 'bg-amber-500/10 text-amber-400 border-amber-500/30' :
                          'bg-emerald-500/10 text-emerald-400 border-emerald-500/30'
                        }`}>
                          {scan.risk}
                        </span>
                      </td>
                      <td className="py-3 text-slate-500">{scan.date}</td>
                      <td className="py-3 text-right">
                        <Link
                          href={`/reports/${scan.id}`}
                          className="inline-flex items-center gap-1 text-cyan-400 hover:text-cyan-300 font-semibold"
                        >
                          <span>View XAI</span>
                          <ArrowUpRight className="h-3.5 w-3.5" />
                        </Link>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
