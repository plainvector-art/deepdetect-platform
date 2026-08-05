'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { LayoutDashboard, Scan, FileText, ShieldAlert, Settings, Terminal, Activity, HelpCircle } from 'lucide-react';

const navItems = [
  { label: 'Overview Dashboard', href: '/dashboard', icon: LayoutDashboard },
  { label: 'Forensic Scanner', href: '/scan', icon: Scan, badge: 'Live' },
  { label: 'Forensic Reports', href: '/reports', icon: FileText },
  { label: 'Admin Control', href: '/admin', icon: Terminal },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 shrink-0 border-r border-white/10 bg-[#070c17]/90 min-h-[calc(100vh-4rem)] p-4 flex flex-col justify-between hidden md:flex">
      <div className="space-y-6">
        <div>
          <p className="px-3 text-[10px] font-bold uppercase tracking-widest text-slate-500 mb-2">
            Navigation Console
          </p>
          <nav className="space-y-1">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.href || (item.href !== '/dashboard' && pathname?.startsWith(item.href));
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={`flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-semibold transition-all ${
                    isActive
                      ? 'bg-blue-600/20 text-blue-400 border border-blue-500/30 shadow-lg shadow-blue-900/20'
                      : 'text-slate-400 hover:text-slate-200 hover:bg-white/[0.04]'
                  }`}
                >
                  <div className="flex items-center gap-3">
                    <Icon className={`h-4 w-4 ${isActive ? 'text-cyan-400' : 'text-slate-400'}`} />
                    <span>{item.label}</span>
                  </div>
                  {item.badge && (
                    <span className="px-1.5 py-0.5 text-[9px] font-bold tracking-wider uppercase rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                      {item.badge}
                    </span>
                  )}
                </Link>
              );
            })}
          </nav>
        </div>

        {/* Engine Capability Status */}
        <div className="rounded-xl border border-white/10 bg-white/[0.02] p-3.5 space-y-2">
          <div className="flex items-center justify-between text-[11px]">
            <span className="text-slate-400 font-mono">Engine Nodes</span>
            <span className="text-emerald-400 font-bold font-mono">11 / 11 Active</span>
          </div>
          <div className="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
            <div className="bg-gradient-to-r from-blue-500 to-cyan-400 h-full w-full"></div>
          </div>
          <p className="text-[10px] text-slate-500">Multi-modal Bayesian evidence fusion active.</p>
        </div>
      </div>

      {/* Footer Info */}
      <div className="border-t border-white/10 pt-3">
        <div className="flex items-center gap-2 px-2 text-[11px] text-slate-400">
          <Activity className="h-3.5 w-3.5 text-cyan-400" />
          <span>SIH Enterprise Build 2.4.0</span>
        </div>
      </div>
    </aside>
  );
}
