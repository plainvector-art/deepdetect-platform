'use client';

import React from 'react';

interface ThreatScoreGaugeProps {
  score: number; // 0 - 100
  riskLevel?: string; // LOW, MEDIUM, HIGH, CRITICAL
  size?: number;
}

export default function ThreatScoreGauge({ score, riskLevel = 'LOW', size = 180 }: ThreatScoreGaugeProps) {
  const radius = (size - 24) / 2;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (score / 100) * circumference;

  let colorClass = 'text-emerald-400';
  let bgGlow = 'rgba(16, 185, 129, 0.15)';
  if (score >= 75) {
    colorClass = 'text-red-500';
    bgGlow = 'rgba(239, 68, 68, 0.2)';
  } else if (score >= 50) {
    colorClass = 'text-amber-500';
    bgGlow = 'rgba(245, 158, 11, 0.2)';
  } else if (score >= 25) {
    colorClass = 'text-blue-400';
    bgGlow = 'rgba(59, 130, 246, 0.15)';
  }

  return (
    <div className="relative flex flex-col items-center justify-center" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90 transform">
        {/* Background Track */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          stroke="rgba(255, 255, 255, 0.08)"
          strokeWidth="10"
          fill="transparent"
        />
        {/* Animated Progress Ring */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          stroke="currentColor"
          strokeWidth="10"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          strokeLinecap="round"
          fill="transparent"
          className={`${colorClass} transition-all duration-1000 ease-out`}
          style={{ filter: `drop-shadow(0px 0px 8px ${bgGlow})` }}
        />
      </svg>
      {/* Center Score Label */}
      <div className="absolute flex flex-col items-center justify-center text-center">
        <span className={`text-4xl font-extrabold tracking-tight ${colorClass}`}>{score}</span>
        <span className="text-[10px] font-mono uppercase tracking-widest text-slate-400">/ 100 Risk</span>
        <span className={`mt-1 px-2 py-0.5 rounded text-[10px] font-extrabold uppercase tracking-wider border ${
          score >= 75 ? 'bg-red-500/10 text-red-400 border-red-500/30' :
          score >= 50 ? 'bg-amber-500/10 text-amber-400 border-amber-500/30' :
          score >= 25 ? 'bg-blue-500/10 text-blue-400 border-blue-500/30' :
          'bg-emerald-500/10 text-emerald-400 border-emerald-500/30'
        }`}>
          {riskLevel}
        </span>
      </div>
    </div>
  );
}
