'use client';

import React from 'react';
import { Activity } from 'lucide-react';

interface TemporalTimelineProps {
  frames?: number;
}

export const TemporalTimeline: React.FC<TemporalTimelineProps> = ({ frames = 10 }) => {
  // Generate frame scores mockup
  const frameScores = Array.from({ length: frames }, (_, i) => ({
    frame: i + 1,
    score: Math.min(100, Math.floor(15 + Math.random() * 70 + (i > 4 && i < 8 ? 25 : 0)))
  }));

  return (
    <div className="glass-panel p-4 rounded-2xl space-y-4">
      <div className="flex items-center space-x-2">
        <Activity className="w-5 h-5 text-purple-400" />
        <h3 className="text-sm font-bold font-heading text-white">Video Temporal Consistency Graph</h3>
      </div>

      <div className="flex items-end space-x-2 h-32 pt-6 pb-2 border-b border-gray-800">
        {frameScores.map((f) => (
          <div key={f.frame} className="flex-1 flex flex-col items-center space-y-1">
            <div
              className={`w-full rounded-t transition-all ${
                f.score >= 65 ? 'bg-rose-500' : f.score >= 30 ? 'bg-amber-500' : 'bg-emerald-500'
              }`}
              style={{ height: `${f.score}%` }}
              title={`Frame ${f.frame}: ${f.score} score`}
            ></div>
            <span className="text-[10px] text-gray-500">F{f.frame}</span>
          </div>
        ))}
      </div>

      <div className="flex justify-between text-xs text-gray-400">
        <span>Frame Sampling Rate: 1 FPS</span>
        <span>Peak Anomaly Spike: <strong className="text-rose-400">Frame 6 (88.5)</strong></span>
      </div>
    </div>
  );
};
