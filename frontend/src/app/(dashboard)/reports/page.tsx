'use client';

import React from 'react';
import Link from 'next/link';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import { FileText, ArrowUpRight, Download, Search, ShieldAlert, CheckCircle2 } from 'lucide-react';

const mockReports = [
  { id: 'scn-9021', name: 'ceo_voice_memo_urgent.wav', type: 'AUDIO', score: 94.2, risk: 'CRITICAL', date: '2026-08-05 23:15:00 UTC', sha256: 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' },
  { id: 'scn-9020', name: 'id_verification_card.jpg', type: 'IMAGE', score: 28.5, risk: 'LOW', date: '2026-08-05 22:50:12 UTC', sha256: '9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08' },
  { id: 'scn-9019', name: 'invoice_transfer_scam.txt', type: 'TEXT', score: 88.0, risk: 'HIGH', date: '2026-08-05 21:40:05 UTC', sha256: '5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8' },
  { id: 'scn-9018', name: 'http://secure-login-bank-auth.xyz', type: 'URL', score: 96.0, risk: 'CRITICAL', date: '2026-08-05 20:10:00 UTC', sha256: '6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b' },
  { id: 'scn-9017', name: 'contract_amendment_v2.pdf', type: 'DOCUMENT', score: 14.0, risk: 'LOW', date: '2026-08-05 18:30:22 UTC', sha256: 'd41d8cd98f00b204e9800998ecf8427e' },
];

export default function ReportsPage() {
  const [searchTerm, setSearchTerm] = React.useState('');

  const filtered = mockReports.filter((r) =>
    r.name.toLowerCase().includes(searchTerm.toLowerCase()) || r.id.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/10 pb-5">
            <div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
                Forensic Report Repository
              </h1>
              <p className="text-xs text-slate-400 mt-1">
                Access tamper-proof XAI forensic reports, SHA-256 evidence logs, and MITRE ATT&CK mitigation plans.
              </p>
            </div>
          </div>

          <div className="glass-card p-6 rounded-2xl space-y-4">
            <div className="flex items-center gap-3">
              <div className="relative flex-1">
                <Search className="absolute left-3 top-3 h-4 w-4 text-slate-500" />
                <input
                  type="text"
                  placeholder="Search reports by Scan ID or filename..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-9 pr-4 py-2.5 rounded-xl border border-white/10 bg-slate-950 text-xs font-mono text-white focus:outline-none focus:border-cyan-400"
                />
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono">
                <thead className="border-b border-white/10 text-slate-500 uppercase text-[10px]">
                  <tr>
                    <th className="pb-3 font-semibold">Report ID</th>
                    <th className="pb-3 font-semibold">Asset File Name</th>
                    <th className="pb-3 font-semibold">Modality</th>
                    <th className="pb-3 font-semibold">Consensus Score</th>
                    <th className="pb-3 font-semibold">Risk Level</th>
                    <th className="pb-3 font-semibold">SHA-256 Custody Hash</th>
                    <th className="pb-3 font-semibold text-right">View Report</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {filtered.map((report) => (
                    <tr key={report.id} className="hover:bg-white/[0.04] transition-colors">
                      <td className="py-3.5 text-cyan-400 font-bold">{report.id}</td>
                      <td className="py-3.5 font-semibold text-slate-200 truncate max-w-[200px]">{report.name}</td>
                      <td className="py-3.5 text-slate-400">{report.type}</td>
                      <td className="py-3.5 font-bold">{report.score}%</td>
                      <td className="py-3.5">
                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold border ${
                          report.risk === 'CRITICAL' ? 'bg-red-500/10 text-red-400 border-red-500/30' :
                          report.risk === 'HIGH' ? 'bg-amber-500/10 text-amber-400 border-amber-500/30' :
                          'bg-emerald-500/10 text-emerald-400 border-emerald-500/30'
                        }`}>
                          {report.risk}
                        </span>
                      </td>
                      <td className="py-3.5 text-slate-500 truncate max-w-[140px]">{report.sha256}</td>
                      <td className="py-3.5 text-right">
                        <Link
                          href={`/reports/${report.id}`}
                          className="inline-flex items-center gap-1 text-cyan-400 hover:text-cyan-300 font-semibold"
                        >
                          <span>Open XAI</span>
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
