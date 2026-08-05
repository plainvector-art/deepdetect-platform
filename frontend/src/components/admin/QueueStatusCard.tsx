import React from 'react';
import { Cpu, Server, Activity, AlertCircle } from 'lucide-react';

export const QueueStatusCard: React.FC = () => {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div className="glass-card p-4 rounded-xl flex items-center space-x-4">
        <div className="p-3 rounded-xl bg-blue-500/10 text-blue-400 border border-blue-500/20">
          <Cpu className="w-6 h-6" />
        </div>
        <div>
          <span className="text-xs text-gray-400">GPU Celery Workers</span>
          <h4 className="text-xl font-bold font-heading text-white">4 Active (CUDA)</h4>
        </div>
      </div>

      <div className="glass-card p-4 rounded-xl flex items-center space-x-4">
        <div className="p-3 rounded-xl bg-purple-500/10 text-purple-400 border border-purple-500/20">
          <Server className="w-6 h-6" />
        </div>
        <div>
          <span className="text-xs text-gray-400">Redis Task Queue</span>
          <h4 className="text-xl font-bold font-heading text-white">0 Jobs Pending</h4>
        </div>
      </div>

      <div className="glass-card p-4 rounded-xl flex items-center space-x-4">
        <div className="p-3 rounded-xl bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
          <Activity className="w-6 h-6" />
        </div>
        <div>
          <span className="text-xs text-gray-400">Inference Latency (p95)</span>
          <h4 className="text-xl font-bold font-heading text-white">1.12 seconds</h4>
        </div>
      </div>

      <div className="glass-card p-4 rounded-xl flex items-center space-x-4">
        <div className="p-3 rounded-xl bg-amber-500/10 text-amber-400 border border-amber-500/20">
          <AlertCircle className="w-6 h-6" />
        </div>
        <div>
          <span className="text-xs text-gray-400">Threat Feed Status</span>
          <h4 className="text-xl font-bold font-heading text-white">100% Operational</h4>
        </div>
      </div>
    </div>
  );
};
