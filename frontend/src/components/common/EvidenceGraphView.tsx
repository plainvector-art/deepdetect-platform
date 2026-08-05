'use client';

import React from 'react';
import { Network, Cpu, ShieldAlert, FileText, Database, Eye } from 'lucide-react';

interface Node {
  id: string;
  label: string;
  score: number;
  weight: number;
  severity: string;
}

interface EvidenceGraphViewProps {
  nodes?: Node[];
}

export default function EvidenceGraphView({ nodes = [] }: EvidenceGraphViewProps) {
  const defaultNodes: Node[] = [
    { id: 'face', label: 'Face Deepfake Model', score: 84.5, weight: 0.30, severity: 'HIGH' },
    { id: 'spectral', label: 'FFT Spectral Noise', score: 72.0, weight: 0.15, severity: 'HIGH' },
    { id: 'ela', label: 'Error Level Analysis (ELA)', score: 68.0, weight: 0.15, severity: 'MEDIUM' },
    { id: 'exif', label: 'EXIF Editing Score', score: 45.0, weight: 0.10, severity: 'MEDIUM' },
    { id: 'intel', label: 'VirusTotal & Threat Intel', score: 92.0, weight: 0.35, severity: 'CRITICAL' },
  ];

  const activeNodes = nodes.length > 0 ? nodes : defaultNodes;

  return (
    <div className="rounded-xl border border-white/10 bg-[#0c1220] p-5 space-y-4">
      <div className="flex items-center justify-between border-b border-white/10 pb-3">
        <div className="flex items-center gap-2">
          <Network className="h-4 w-4 text-cyan-400" />
          <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Interactive AI Evidence Graph & Bayesian Consensus
          </h4>
        </div>
        <span className="text-[10px] font-mono bg-blue-500/10 text-blue-300 border border-blue-500/20 px-2 py-0.5 rounded">
          {activeNodes.length} Active Nodes
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        {activeNodes.map((node) => {
          let badgeColor = 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30';
          if (node.severity === 'CRITICAL' || node.score >= 80) {
            badgeColor = 'bg-red-500/10 text-red-400 border-red-500/30';
          } else if (node.severity === 'HIGH' || node.score >= 50) {
            badgeColor = 'bg-amber-500/10 text-amber-400 border-amber-500/30';
          }

          return (
            <div
              key={node.id}
              className="p-3.5 rounded-lg border border-white/10 bg-white/[0.02] hover:bg-white/[0.05] transition-all space-y-2 group"
            >
              <div className="flex items-center justify-between">
                <span className="text-xs font-semibold text-slate-200 group-hover:text-cyan-300 transition-colors">
                  {node.label}
                </span>
                <span className={`text-[10px] font-mono px-2 py-0.5 rounded font-bold border ${badgeColor}`}>
                  {node.score}%
                </span>
              </div>
              <div className="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
                <div
                  className={`h-full ${node.score >= 75 ? 'bg-red-500' : node.score >= 50 ? 'bg-amber-500' : 'bg-emerald-400'}`}
                  style={{ width: `${node.score}%` }}
                ></div>
              </div>
              <div className="flex justify-between text-[10px] text-slate-400 font-mono">
                <span>Weight: {(node.weight * 100).toFixed(0)}%</span>
                <span>Severity: {node.severity}</span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
