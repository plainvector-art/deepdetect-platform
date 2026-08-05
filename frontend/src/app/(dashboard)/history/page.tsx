'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { History, Search, FileText, Image, Video, Music, ExternalLink, Download } from 'lucide-react';

export default function HistoryPage() {
  const [searchTerm, setSearchTerm] = useState('');

  const sampleScans = [
    {
      id: '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d',
      name: 'suspicious_ceo_portrait.jpg',
      type: 'IMAGE',
      score: 88.5,
      level: 'HIGH',
      date: '2026-08-05 23:02'
    },
    {
      id: 'a2f8194b-1102-4c91-a119-9182b81b19aa',
      name: 'bec_wire_request.txt',
      type: 'TEXT',
      score: 92.0,
      level: 'CRITICAL',
      date: '2026-08-05 22:45'
    },
    {
      id: 'c51920aa-881b-4192-9111-a881928019ab',
      name: 'client_call_recording.mp3',
      type: 'AUDIO',
      score: 12.0,
      level: 'LOW',
      date: '2026-08-05 21:15'
    },
    {
      id: 'd9182741-471b-4819-9912-f1928172918a',
      name: 'phishing_url_target.xyz',
      type: 'URL',
      score: 78.0,
      level: 'HIGH',
      date: '2026-08-05 20:30'
    }
  ];

  const filteredScans = sampleScans.filter((s) =>
    s.name.toLowerCase().includes(searchTerm.toLowerCase()) || s.type.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="max-w-7xl mx-auto px-6 py-8 space-y-8">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-extrabold font-heading text-white">Forensic Scan History</h1>
          <p className="text-sm text-gray-400 mt-1">Search, review, and export past multi-modal analysis reports.</p>
        </div>

        <div className="relative w-72">
          <Search className="w-4 h-4 text-gray-400 absolute left-3 top-3" />
          <input
            type="text"
            placeholder="Search scans by name or type..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pl-9 pr-4 py-2 rounded-xl bg-gray-900/80 border border-gray-800 text-xs text-gray-200 placeholder-gray-500 focus:outline-none focus:border-blue-500"
          />
        </div>
      </div>

      <div className="glass-panel rounded-2xl overflow-hidden border border-gray-800">
        <table className="w-full text-left text-xs">
          <thead className="bg-black/50 border-b border-gray-800 text-gray-400">
            <tr>
              <th className="p-4">Asset Name</th>
              <th className="p-4">Type</th>
              <th className="p-4">Risk Score</th>
              <th className="p-4">Risk Level</th>
              <th className="p-4">Completed Date</th>
              <th className="p-4 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-800/60">
            {filteredScans.map((scan) => (
              <tr key={scan.id} className="hover:bg-gray-800/30 transition-all">
                <td className="p-4 font-semibold text-white truncate max-w-xs">{scan.name}</td>
                <td className="p-4 text-blue-400 font-medium">{scan.type}</td>
                <td className="p-4 font-mono font-bold">{scan.score}</td>
                <td className="p-4">
                  <span
                    className={`px-2.5 py-1 rounded-full text-[11px] font-semibold border ${
                      scan.level === 'CRITICAL'
                        ? 'bg-red-500/20 text-red-400 border-red-500/40'
                        : scan.level === 'HIGH'
                        ? 'bg-amber-500/20 text-amber-400 border-amber-500/40'
                        : 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40'
                    }`}
                  >
                    {scan.level}
                  </span>
                </td>
                <td className="p-4 text-gray-400 font-mono">{scan.date}</td>
                <td className="p-4 text-right space-x-3">
                  <Link
                    href={`/reports/${scan.id}`}
                    className="inline-flex items-center space-x-1 text-blue-400 hover:text-blue-300 font-semibold"
                  >
                    <span>View Report</span>
                    <ExternalLink className="w-3 h-3" />
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
