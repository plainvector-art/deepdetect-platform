'use client';

import React, { useState } from 'react';
import { Eye, Layers, Zap, Sliders, Target } from 'lucide-react';

interface HeatmapViewerProps {
  imageSrc?: string;
  discrepancyScore?: number;
  forgeryRegions?: Record<string, string>;
}

export default function HeatmapViewer({ imageSrc, discrepancyScore = 64.2, forgeryRegions }: HeatmapViewerProps) {
  const [activeTab, setActiveTab] = useState<'ORIGINAL' | 'ELA_GRID' | 'SPECTRAL'>('ELA_GRID');
  const [opacity, setOpacity] = useState(0.75);

  const regions = forgeryRegions || {
    Face: '81%',
    Hair: '72%',
    Background: '18%',
    Edges: '45%'
  };

  return (
    <div className="rounded-xl border border-white/10 bg-[#0c1220] p-5 space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-white/10 pb-3">
        <div className="flex items-center gap-2">
          <Layers className="h-4 w-4 text-cyan-400" />
          <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Forensic ELA Overlay & Regional Forgery Heatmap
          </h4>
        </div>
        <div className="flex items-center gap-1 bg-slate-900/80 p-1 rounded-lg border border-white/10">
          {(['ORIGINAL', 'ELA_GRID', 'SPECTRAL'] as const).map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-2.5 py-1 text-[10px] font-mono font-semibold rounded transition-colors ${
                activeTab === tab ? 'bg-blue-600 text-white' : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              {tab.replace('_', ' ')}
            </button>
          ))}
        </div>
      </div>

      <div className="relative aspect-video w-full overflow-hidden rounded-xl border border-white/10 bg-slate-950 flex items-center justify-center">
        {imageSrc ? (
          <div className="relative w-full h-full">
            <img src={imageSrc} alt="Forensic asset" className="object-contain w-full h-full" />
            {activeTab !== 'ORIGINAL' && (
              <div
                className="absolute inset-0 pointer-events-none mix-blend-color-dodge transition-opacity duration-300"
                style={{
                  opacity,
                  background:
                    activeTab === 'ELA_GRID'
                      ? 'radial-gradient(circle at 40% 40%, rgba(239, 68, 68, 0.8), rgba(245, 158, 11, 0.4) 40%, transparent 70%)'
                      : 'radial-gradient(circle at 60% 30%, rgba(6, 182, 212, 0.8), rgba(99, 102, 241, 0.4) 50%, transparent 80%)',
                }}
              />
            )}
          </div>
        ) : (
          <div className="relative w-full h-full flex flex-col items-center justify-center p-6 text-center space-y-3">
            <div
              className="absolute inset-0 pointer-events-none"
              style={{
                opacity,
                background:
                  activeTab === 'ELA_GRID'
                    ? 'radial-gradient(circle at 50% 50%, rgba(239, 68, 68, 0.4), rgba(245, 158, 11, 0.2) 50%, transparent 80%)'
                    : 'radial-gradient(circle at 50% 50%, rgba(6, 182, 212, 0.4), rgba(99, 102, 241, 0.2) 50%, transparent 80%)',
              }}
            />
            <Zap className="h-10 w-10 text-cyan-400 animate-pulse" />
            <div>
              <p className="text-xs font-semibold text-slate-200">Error Level Analysis Grid ({activeTab})</p>
              <p className="text-[11px] text-slate-400">High-frequency pixel discrepancies highlighted in red spectrum.</p>
            </div>
          </div>
        )}
      </div>

      {/* Localized Spatial Forgery Regions Breakdown */}
      <div className="p-3 rounded-lg border border-white/10 bg-white/[0.02] space-y-2">
        <div className="flex items-center gap-1.5 text-xs font-bold text-slate-300 font-mono">
          <Target className="h-3.5 w-3.5 text-cyan-400" />
          <span>Spatial Forgery Region Breakdown:</span>
        </div>
        <div className="grid grid-cols-4 gap-2 text-center font-mono text-xs">
          {Object.entries(regions).map(([region, score]) => (
            <div key={region} className="p-2 rounded bg-slate-900/80 border border-white/5 space-y-0.5">
              <span className="text-[10px] text-slate-400 uppercase">{region}</span>
              <p className={`font-extrabold ${parseInt(score) >= 60 ? 'text-red-400' : 'text-emerald-400'}`}>{score}</p>
            </div>
          ))}
        </div>
      </div>

      <div className="flex items-center justify-between text-xs text-slate-400 font-mono pt-1">
        <div className="flex items-center gap-2">
          <Sliders className="h-3.5 w-3.5 text-cyan-400" />
          <span>Heatmap Intensity:</span>
          <input
            type="range"
            min="0.1"
            max="1"
            step="0.05"
            value={opacity}
            onChange={(e) => setOpacity(parseFloat(e.target.value))}
            className="w-24 accent-blue-500"
          />
        </div>
        <span className="text-cyan-400 font-bold">Discrepancy Score: {discrepancyScore}%</span>
      </div>
    </div>
  );
}
