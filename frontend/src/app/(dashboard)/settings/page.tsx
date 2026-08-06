'use client';

import React, { useState } from 'react';
import Navbar from '@/components/common/Navbar';
import Sidebar from '@/components/common/Sidebar';
import { Key, Shield, HardDrive, Bell } from 'lucide-react';

export default function SettingsPage() {
  const [zeroRetention, setZeroRetention] = useState(false);
  const [apiKey] = useState('dd_live_sk_9a8b7c6d5e4f3a2b1c0d9e8f');

  return (
    <div className="min-h-screen flex flex-col bg-[#060911] text-slate-100">
      <Navbar />

      <div className="flex flex-1">
        <Sidebar />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 space-y-8 overflow-y-auto">
          <div className="border-b border-white/10 pb-5">
            <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">Platform Settings & Governance</h1>
            <p className="text-xs text-slate-400 mt-1">Manage API authentication keys, privacy policies, and security preferences.</p>
          </div>

          {/* API Keys Card */}
          <div className="glass-card p-6 rounded-2xl space-y-4">
            <div className="flex items-center gap-3 pb-3 border-b border-white/10">
              <Key className="w-5 h-5 text-cyan-400" />
              <h3 className="text-sm font-bold uppercase tracking-wider text-slate-200">Enterprise REST API Key</h3>
            </div>

            <p className="text-xs text-slate-400">
              Use this secret key to authenticate programmatic REST API requests (`Authorization: Bearer [API_KEY]`).
            </p>

            <div className="flex items-center gap-3 max-w-xl">
              <input
                type="text"
                readOnly
                value={apiKey}
                className="flex-1 px-4 py-2.5 rounded-xl bg-slate-950 border border-white/10 font-mono text-xs text-cyan-300 select-all"
              />
              <button
                onClick={() => navigator.clipboard.writeText(apiKey)}
                className="px-4 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-semibold text-xs transition-all shadow-lg shadow-blue-600/20"
              >
                Copy Key
              </button>
            </div>
          </div>

          {/* Zero Retention Policy */}
          <div className="glass-card p-6 rounded-2xl space-y-4">
            <div className="flex items-center gap-3 pb-3 border-b border-white/10">
              <HardDrive className="w-5 h-5 text-indigo-400" />
              <h3 className="text-sm font-bold uppercase tracking-wider text-slate-200">Data Retention & Zero-Trace Privacy</h3>
            </div>

            <div className="flex items-center justify-between">
              <div>
                <h4 className="text-xs font-bold text-white">Zero-Retention Ingestion Mode</h4>
                <p className="text-xs text-slate-400 mt-0.5 max-w-xl">
                  When enabled, uploaded media binaries are processed exclusively in RAM scratch space and destroyed immediately after report emission.
                </p>
              </div>

              <button
                onClick={() => setZeroRetention(!zeroRetention)}
                className={`w-12 h-6 flex items-center rounded-full p-1 transition-all ${
                  zeroRetention ? 'bg-emerald-500 justify-end' : 'bg-slate-700 justify-start'
                }`}
              >
                <div className="w-4 h-4 rounded-full bg-white shadow-md"></div>
              </button>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
