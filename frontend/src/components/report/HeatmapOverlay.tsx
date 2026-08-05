'use client';

import React, { useState } from 'react';
import { Eye, EyeOff, Layers } from 'lucide-react';

interface HeatmapOverlayProps {
  imageUrl?: string;
  heatmapUrl?: string;
}

export const HeatmapOverlay: React.FC<HeatmapOverlayProps> = ({ imageUrl, heatmapUrl }) => {
  const [showHeatmap, setShowHeatmap] = useState(true);

  return (
    <div className="glass-panel p-4 rounded-2xl space-y-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-2">
          <Layers className="w-5 h-5 text-blue-400" />
          <h3 className="text-sm font-bold font-heading text-white">Grad-CAM Forgery Heatmap Overlay</h3>
        </div>

        <button
          onClick={() => setShowHeatmap(!showHeatmap)}
          className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-blue-500/10 hover:bg-blue-500/20 text-blue-400 text-xs font-semibold border border-blue-500/30 transition-all"
        >
          {showHeatmap ? (
            <>
              <EyeOff className="w-4 h-4" />
              <span>Hide Heatmap</span>
            </>
          ) : (
            <>
              <Eye className="w-4 h-4" />
              <span>Show Heatmap</span>
            </>
          )}
        </button>
      </div>

      <div className="relative aspect-video w-full rounded-xl overflow-hidden bg-black/50 border border-gray-800 flex items-center justify-center">
        {/* Placeholder image representation with canvas/svg highlight */}
        <div className="absolute inset-0 flex flex-col items-center justify-center text-gray-500 text-xs space-y-2">
          <span>Analyzed Media Stream</span>
        </div>

        {showHeatmap && (
          <div className="absolute inset-0 bg-gradient-radial from-rose-500/30 via-amber-500/10 to-transparent pointer-events-none flex items-center justify-center">
            <div className="w-32 h-32 rounded-full border-2 border-dashed border-rose-500/60 animate-ping opacity-30"></div>
          </div>
        )}
      </div>

      <p className="text-xs text-gray-400">
        Glowing highlight regions indicate neural layer activation zones with elevated manipulation probabilities.
      </p>
    </div>
  );
};
