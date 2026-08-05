'use client';

import React from 'react';
import { CheckCircle2, Loader2, Circle } from 'lucide-react';

export interface StepItem {
  id: string;
  label: string;
  status: 'PENDING' | 'RUNNING' | 'COMPLETED';
}

interface ScanTimelineProps {
  steps: StepItem[];
}

export default function ScanTimeline({ steps }: ScanTimelineProps) {
  return (
    <div className="rounded-xl border border-white/10 bg-[#0c1220] p-5 space-y-4">
      <div className="flex items-center justify-between border-b border-white/10 pb-3">
        <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-2">
          <span className="h-2 w-2 rounded-full bg-cyan-400 animate-pulse"></span>
          Live Pipeline Execution Workflow
        </h4>
        <span className="text-[11px] font-mono text-cyan-400">9 Engine Steps</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
        {steps.map((step, idx) => {
          return (
            <div
              key={step.id}
              className={`flex items-center gap-3 p-3 rounded-lg border text-xs transition-all ${
                step.status === 'COMPLETED'
                  ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300'
                  : step.status === 'RUNNING'
                  ? 'bg-cyan-500/15 border-cyan-400 text-cyan-200 shadow-md shadow-cyan-900/30 animate-pulse'
                  : 'bg-white/[0.02] border-white/5 text-slate-500'
              }`}
            >
              <div>
                {step.status === 'COMPLETED' ? (
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
                ) : step.status === 'RUNNING' ? (
                  <Loader2 className="h-4 w-4 text-cyan-400 animate-spin shrink-0" />
                ) : (
                  <Circle className="h-4 w-4 text-slate-600 shrink-0" />
                )}
              </div>
              <div className="truncate">
                <p className="font-semibold truncate">{idx + 1}. {step.label}</p>
                <p className="text-[10px] font-mono opacity-80 uppercase">
                  {step.status === 'COMPLETED' ? 'Verified' : step.status === 'RUNNING' ? 'Processing...' : 'Queued'}
                </p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
