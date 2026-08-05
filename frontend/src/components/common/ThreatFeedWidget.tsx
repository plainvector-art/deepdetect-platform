'use client';

import React from 'react';
import { ShieldAlert, Globe, FileCode, QrCode, ArrowUpRight } from 'lucide-react';

const mockThreats = [
  {
    id: 'ioc-1',
    type: 'URL',
    value: 'http://auth-verify-secure-bank.xyz',
    category: 'Phishing / Social Engineering',
    score: 96.5,
    severity: 'CRITICAL',
    time: '2 mins ago',
  },
  {
    id: 'ioc-2',
    type: 'VOICE_CLONE',
    value: 'audio_payload_speechbrain_synth.wav',
    category: 'Deepfake Voice Cloning',
    score: 88.0,
    severity: 'HIGH',
    time: '7 mins ago',
  },
  {
    id: 'ioc-3',
    type: 'QR_CODE',
    value: 'https://pay-invoice.kim/gateway-qr',
    category: 'Quishing / Fake QR Code',
    score: 79.2,
    severity: 'HIGH',
    time: '14 mins ago',
  },
  {
    id: 'ioc-4',
    type: 'MALWARE',
    value: 'invoice_urgent_attachment.exe',
    category: 'Trojan Execution Payload',
    score: 99.1,
    severity: 'CRITICAL',
    time: '20 mins ago',
  },
];

export default function ThreatFeedWidget() {
  return (
    <div className="rounded-xl border border-white/10 bg-[#0c1220] p-5 space-y-4">
      <div className="flex items-center justify-between border-b border-white/10 pb-3">
        <div className="flex items-center gap-2">
          <ShieldAlert className="h-4 w-4 text-red-400" />
          <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Live Global Threat Intelligence Stream
          </h4>
        </div>
        <span className="text-[10px] font-mono text-cyan-400 bg-cyan-400/10 px-2 py-0.5 rounded border border-cyan-400/20">
          VirusTotal • SafeBrowsing • WHOIS
        </span>
      </div>

      <div className="space-y-2.5">
        {mockThreats.map((item) => {
          return (
            <div
              key={item.id}
              className="flex items-center justify-between p-3 rounded-lg border border-white/5 bg-white/[0.02] hover:bg-white/[0.05] transition-all group"
            >
              <div className="flex items-center gap-3">
                <div className="p-2 rounded bg-red-500/10 text-red-400 border border-red-500/20">
                  <ShieldAlert className="h-4 w-4" />
                </div>
                <div>
                  <p className="text-xs font-semibold text-slate-200 group-hover:text-cyan-300 font-mono truncate max-w-[220px] sm:max-w-[340px]">
                    {item.value}
                  </p>
                  <p className="text-[10px] text-slate-400">{item.category} • {item.time}</p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <span
                  className={`text-[10px] font-mono font-bold px-2 py-0.5 rounded border ${
                    item.severity === 'CRITICAL'
                      ? 'bg-red-500/10 text-red-400 border-red-500/30'
                      : 'bg-amber-500/10 text-amber-400 border-amber-500/30'
                  }`}
                >
                  {item.score}% Risk
                </span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
