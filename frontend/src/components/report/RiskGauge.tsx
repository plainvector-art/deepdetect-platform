import React from 'react';

interface RiskGaugeProps {
  score: number;
  level: string;
  confidence: number;
}

export const RiskGauge: React.FC<RiskGaugeProps> = ({ score, level, confidence }) => {
  const getBadgeColor = (l: string) => {
    switch (l?.toUpperCase()) {
      case 'CRITICAL':
        return 'bg-red-500/20 text-red-400 border-red-500/40';
      case 'HIGH':
        return 'bg-amber-500/20 text-amber-400 border-amber-500/40';
      case 'MEDIUM':
        return 'bg-yellow-500/20 text-yellow-400 border-yellow-500/40';
      default:
        return 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40';
    }
  };

  const circumference = 2 * Math.PI * 45;
  const strokeDashoffset = circumference - (score / 100) * circumference;

  return (
    <div className="glass-card flex flex-col items-center justify-center rounded-2xl p-6">
      <div className="relative w-40 h-40 flex items-center justify-center">
        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
          <circle
            cx="50"
            cy="50"
            r="45"
            stroke="rgba(255, 255, 255, 0.1)"
            strokeWidth="8"
            fill="transparent"
          />
          <circle
            cx="50"
            cy="50"
            r="45"
            stroke={score >= 65 ? '#F43F5E' : score >= 30 ? '#F59E0B' : '#10B981'}
            strokeWidth="8"
            strokeDasharray={circumference}
            strokeDashoffset={strokeDashoffset}
            strokeLinecap="round"
            fill="transparent"
            className="drop-shadow-[0_0_18px_rgba(34,211,238,0.25)] transition-all duration-1000 ease-out"
          />
        </svg>
        <div className="absolute flex flex-col items-center">
          <span className="text-4xl font-extrabold font-heading text-white">{score}</span>
          <span className="text-xs text-gray-400 font-medium">/ 100 Risk Score</span>
        </div>
      </div>

      <div className="mt-4 flex flex-col items-center space-y-2">
        <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${getBadgeColor(level)}`}>
          {level} RISK
        </span>
        <span className="text-xs text-gray-400">
          Confidence Calibration: <strong className="text-gray-200">{(confidence * 100).toFixed(0)}%</strong>
        </span>
      </div>
    </div>
  );
};
