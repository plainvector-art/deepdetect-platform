'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Shield, Bell, Zap, Radio, Search, User, Terminal, ChevronRight } from 'lucide-react';

export default function Navbar() {
  const [showNotifications, setShowNotifications] = useState(false);

  return (
    <header className="sticky top-0 z-40 w-full border-b border-white/10 bg-[#060911]/85 backdrop-blur-md">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
        {/* Brand Logo */}
        <div className="flex items-center gap-6">
          <Link href="/" className="flex items-center gap-3 group">
            <div className="relative flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-blue-600 to-indigo-700 text-white shadow-lg shadow-blue-900/30 group-hover:scale-105 transition-transform">
              <Shield className="h-5 w-5 text-cyan-200" />
              <span className="absolute -top-1 -right-1 flex h-3 w-3">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-cyan-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-3 w-3 bg-cyan-500"></span>
              </span>
            </div>
            <div>
              <span className="text-lg font-bold tracking-tight text-white flex items-center gap-1.5">
                DEEP<span className="text-cyan-400">DETECT</span>
                <span className="text-[10px] uppercase font-bold tracking-widest px-1.5 py-0.5 rounded bg-blue-500/20 text-blue-300 border border-blue-500/30">
                  XAI Enterprise
                </span>
              </span>
              <p className="text-[10px] text-slate-400 font-mono tracking-wider">SIH 2026 PLATFORM</p>
            </div>
          </Link>

          {/* System Defense Pill */}
          <div className="hidden md:flex items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/10 px-3 py-1 text-xs font-mono text-emerald-400">
            <Radio className="h-3.5 w-3.5 animate-pulse text-emerald-400" />
            <span>DEFCON 1 • ENGINES ONLINE</span>
          </div>
        </div>

        {/* Global Quick Actions */}
        <div className="flex items-center gap-3">
          <Link
            href="/scan"
            className="flex items-center gap-2 rounded-lg bg-blue-600 hover:bg-blue-500 px-4 py-2 text-xs font-semibold text-white shadow-lg shadow-blue-600/20 transition-all hover:scale-[1.02]"
          >
            <Zap className="h-4 w-4 text-cyan-300" />
            <span>New Forensic Scan</span>
          </Link>

          {/* Notification Button */}
          <div className="relative">
            <button
              onClick={() => setShowNotifications(!showNotifications)}
              className="relative p-2 text-slate-400 hover:text-white rounded-lg hover:bg-white/5 transition-colors border border-transparent hover:border-white/10"
              aria-label="Notifications"
            >
              <Bell className="h-4 w-4" />
              <span className="absolute top-1.5 right-1.5 h-2 w-2 rounded-full bg-cyan-400" />
            </button>

            {showNotifications && (
              <div className="absolute right-0 mt-2 w-80 rounded-xl border border-white/10 bg-[#0c1220] p-4 shadow-2xl z-50 animate-in fade-in slide-in-from-top-2">
                <div className="flex items-center justify-between border-b border-white/10 pb-3 mb-3">
                  <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">Live Threat Feed Alerts</h4>
                  <span className="text-[10px] text-cyan-400 bg-cyan-400/10 px-2 py-0.5 rounded">3 New</span>
                </div>
                <div className="space-y-2 text-xs">
                  <div className="p-2 rounded bg-red-500/10 border border-red-500/20 text-slate-300">
                    <p className="font-semibold text-red-400">Deepfake Voice Clone Detected</p>
                    <p className="text-[11px] text-slate-400">Audio asset flagged 96.4% synthetic risk.</p>
                  </div>
                  <div className="p-2 rounded bg-amber-500/10 border border-amber-500/20 text-slate-300">
                    <p className="font-semibold text-amber-400">Phishing Domain Flagged</p>
                    <p className="text-[11px] text-slate-400">OpenPhish match on domain auth-secure-bank.xyz</p>
                  </div>
                </div>
              </div>
            )}
          </div>

          <Link
            href="/admin"
            className="flex items-center gap-1.5 px-3 py-2 text-xs font-mono text-slate-300 hover:text-white rounded-lg hover:bg-white/5 border border-white/10 transition-colors"
          >
            <Terminal className="h-3.5 w-3.5 text-cyan-400" />
            <span className="hidden sm:inline">Admin Console</span>
          </Link>
        </div>
      </div>
    </header>
  );
}
