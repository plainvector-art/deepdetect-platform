'use client';

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import { History, Search, FileText, ExternalLink, Download, RefreshCw } from 'lucide-react';

interface HistoryItem {
  id: string;
  name: string;
  type: string;
  score: number;
  level: string;
  verdict: string;
  date: string;
}

export default function HistoryPage() {
  const [searchTerm, setSearchTerm] = useState('');
  const [scans, setScans] = useState<HistoryItem[]>([]);
  const [loading, setLoading] = useState(true);

  const fallbackScans: HistoryItem[] = [
    {
      id: '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d',
      name: 'suspicious_ceo_portrait.jpg',
      type: 'IMAGE',
      score: 88.5,
      level: 'HIGH',
      verdict: 'LIKELY_AI_GENERATED',
      date: '2026-08-06 21:00'
    },
    {
      id: 'a2f8194b-1102-4c91-a119-9182b81b19aa',
      name: 'bec_wire_request.txt',
      type: 'TEXT',
      score: 92.0,
      level: 'CRITICAL',
      verdict: 'HIGH_CONFIDENCE_AI_GENERATED',
      date: '2026-08-06 20:45'
    },
    {
      id: 'c51920aa-881b-4192-9111-a881928019ab',
      name: 'client_call_recording.mp3',
      type: 'AUDIO',
      score: 12.0,
      level: 'LOW',
      verdict: 'AUTHENTIC',
      date: '2026-08-06 19:15'
    },
    {
      id: 'd9182741-471b-4819-9912-f1928172918a',
      name: 'phishing_url_target.xyz',
      type: 'URL',
      score: 78.0,
      level: 'HIGH',
      verdict: 'SUSPICIOUS',
      date: '2026-08-06 18:30'
    }
  ];

  const fetchHistory = async () => {
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/api/v1/scans/history');
      if (res.ok) {
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) {
          const mapped: HistoryItem[] = data.map((item: any) => ({
            id: item.scan_id,
            name: item.file_name || 'Asset scan',
            type: item.asset_type || 'IMAGE',
            score: item.risk_score ?? 0,
            level: item.risk_level || 'LOW',
            verdict: item.verdict_label || 'INCONCLUSIVE',
            date: item.created_at ? new Date(item.created_at).toLocaleString() : new Date().toLocaleString()
          }));
          setScans(mapped);
          setLoading(false);
          return;
        }
      }
      setScans(fallbackScans);
    } catch (e) {
      setScans(fallbackScans);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const filteredScans = scans.filter((s) =>
    s.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    s.type.toLowerCase().includes(searchTerm.toLowerCase()) ||
    s.verdict.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/10 pb-5">
            <div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">Forensic Scan History</h1>
              <p className="text-xs text-slate-400 mt-1">Search, review, and export past multi-modal analysis reports.</p>
            </div>

            <div className="flex items-center gap-3">
              <button
                onClick={fetchHistory}
                className="p-2 rounded-xl bg-white/5 hover:bg-white/10 text-slate-300 border border-white/10 transition-colors"
                title="Refresh history"
              >
                <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin text-cyan-400' : ''}`} />
              </button>
              <div className="relative w-72">
                <Search className="w-4 h-4 text-slate-500 absolute left-3 top-3" />
                <input
                  type="text"
                  placeholder="Search scans by name or type..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-9 pr-4 py-2 rounded-xl bg-slate-950 border border-white/10 text-xs font-mono text-slate-200 placeholder-slate-500 focus:outline-none focus:border-cyan-400"
                />
              </div>
            </div>
          </div>

          <div className="glass-card rounded-2xl overflow-hidden p-4 border border-white/10">
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono">
                <thead className="border-b border-white/10 text-slate-500 uppercase text-[10px]">
                  <tr>
                    <th className="p-3 font-semibold">Asset Name</th>
                    <th className="p-3 font-semibold">Type</th>
                    <th className="p-3 font-semibold">Verdict</th>
                    <th className="p-3 font-semibold">Risk Score</th>
                    <th className="p-3 font-semibold">Risk Level</th>
                    <th className="p-3 font-semibold">Completed Date</th>
                    <th className="p-3 font-semibold text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {filteredScans.map((scan) => (
                    <tr key={scan.id} className="hover:bg-white/[0.04] transition-colors">
                      <td className="p-3 font-semibold text-slate-200 truncate max-w-xs">{scan.name}</td>
                      <td className="p-3 text-cyan-400 font-medium">{scan.type}</td>
                      <td className="p-3 font-semibold text-white">{scan.verdict.replace('_', ' ')}</td>
                      <td className="p-3 font-bold">{Math.round(scan.score)}%</td>
                      <td className="p-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-bold border ${
                            scan.level === 'CRITICAL'
                              ? 'bg-red-500/10 text-red-400 border-red-500/30'
                              : scan.level === 'HIGH'
                              ? 'bg-amber-500/10 text-amber-400 border-amber-500/30'
                              : 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30'
                          }`}
                        >
                          {scan.level}
                        </span>
                      </td>
                      <td className="p-3 text-slate-500">{scan.date}</td>
                      <td className="p-3 text-right">
                        <Link
                          href={`/reports/${scan.id}`}
                          className="inline-flex items-center gap-1 text-cyan-400 hover:text-cyan-300 font-semibold"
                        >
                          <span>View Report</span>
                          <ExternalLink className="w-3.5 h-3.5" />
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

