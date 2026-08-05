'use client';

import React, { useState } from 'react';
import { Key, Shield, HardDrive, Bell } from 'lucide-react';

export default function SettingsPage() {
  const [zeroRetention, setZeroRetention] = useState(false);
  const [apiKey] = useState('dd_live_sk_9a8b7c6d5e4f3a2b1c0d9e8f');

  return (
    <div className="max-w-5xl mx-auto px-6 py-8 space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold font-heading text-white">Platform Settings & Governance</h1>
        <p className="text-sm text-gray-400 mt-1">Manage API authentication keys, privacy policies, and security preferences.</p>
      </div>

      {/* API Keys Card */}
      <div className="glass-panel p-6 rounded-2xl space-y-4">
        <div className="flex items-center space-x-3 pb-3 border-b border-gray-800">
          <Key className="w-5 h-5 text-blue-400" />
          <h3 className="text-lg font-bold font-heading text-white">Enterprise REST API Key</h3>
        </div>

        <p className="text-xs text-gray-400">
          Use this secret key to authenticate programmatic REST API requests (`Authorization: Bearer [API_KEY]`).
        </p>

        <div className="flex items-center space-x-3 max-w-xl">
          <input
            type="text"
            readOnly
            value={apiKey}
            className="flex-1 px-4 py-2.5 rounded-xl bg-black/50 border border-gray-800 font-mono text-xs text-gray-200 select-all"
          />
          <button
            onClick={() => navigator.clipboard.writeText(apiKey)}
            className="px-4 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-semibold text-xs transition-all"
          >
            Copy Key
          </button>
        </div>
      </div>

      {/* Zero Retention Policy */}
      <div className="glass-panel p-6 rounded-2xl space-y-4">
        <div className="flex items-center space-x-3 pb-3 border-b border-gray-800">
          <HardDrive className="w-5 h-5 text-purple-400" />
          <h3 className="text-lg font-bold font-heading text-white">Data Retention & Zero-Trace Privacy</h3>
        </div>

        <div className="flex items-center justify-between">
          <div>
            <h4 className="text-sm font-semibold text-white">Zero-Retention Ingestion Mode</h4>
            <p className="text-xs text-gray-400 mt-0.5">
              When enabled, uploaded media binaries are processed exclusively in RAM scratch space and destroyed immediately after report emission.
            </p>
          </div>

          <button
            onClick={() => setZeroRetention(!zeroRetention)}
            className={`w-12 h-6 flex items-center rounded-full p-1 transition-all ${
              zeroRetention ? 'bg-emerald-500 justify-end' : 'bg-gray-700 justify-start'
            }`}
          >
            <div className="w-4 h-4 rounded-full bg-white shadow-md"></div>
          </button>
        </div>
      </div>
    </div>
  );
}
