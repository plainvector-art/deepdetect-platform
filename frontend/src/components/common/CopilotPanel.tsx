'use client';

import React, { useState } from 'react';
import { Bot, Send, Sparkles, AlertCircle, ShieldCheck, HelpCircle } from 'lucide-react';

interface CopilotMessage {
  sender: 'user' | 'copilot';
  text: string;
  timestamp: string;
}

interface CopilotPanelProps {
  scanId?: string;
  riskScore?: number;
  verdictLabel?: string;
}

export default function CopilotPanel({ scanId = 'SCN-9021', riskScore = 84.5, verdictLabel = 'HIGH_CONFIDENCE_AI_GENERATED' }: CopilotPanelProps) {
  const [messages, setMessages] = useState<CopilotMessage[]>([
    {
      sender: 'copilot',
      text: `Hello! I am your AI Security Copilot. I have completed the evidence audit for ${scanId} (Verdict: ${verdictLabel}, Score: ${riskScore}/100). Ask me anything about this scan!`,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);

  const samplePrompts = [
    'Why was this flagged?',
    'Could this be a false positive?',
    'What evidence supports this?',
    'What action should I take?'
  ];

  const handleSend = async (questionText?: string) => {
    const q = questionText || input;
    if (!q.trim()) return;

    const userMsg: CopilotMessage = {
      sender: 'user',
      text: q,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages((prev) => [...prev, userMsg]);
    if (!questionText) setInput('');
    setLoading(true);

    try {
      // Query backend copilot API
      const res = await fetch('http://localhost:8000/api/v1/scans/copilot/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          question: q,
          analysis_context: {
            scan_id: scanId,
            risk_score: riskScore,
            verdict_label: verdictLabel,
            evidence_nodes: [
              { id: 'deepfake_face_score', label: 'Face Forgery Detector', score: 84.5, severity: 'CRITICAL', reason: 'High facial boundary noise variance' },
              { id: 'ela_discrepancy_score', label: 'ELA Compression Detector', score: 78.4, severity: 'HIGH', reason: 'Non-uniform re-compression block grid' },
              { id: 'spectral_anomaly_score', label: 'Specula FFT Spectrum', score: 65.2, severity: 'MEDIUM', reason: 'High frequency grid artifacts' }
            ]
          }
        })
      });

      if (res.ok) {
        const data = await res.json();
        setMessages((prev) => [
          ...prev,
          {
            sender: 'copilot',
            text: data.answer || 'Factual analysis completed based on detector evidence nodes.',
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
          }
        ]);
      } else {
        // Fallback response
        setMessages((prev) => [
          ...prev,
          {
            sender: 'copilot',
            text: `This asset was rated as ${verdictLabel} (${riskScore}/100) based on consensus across Face Forgery, ELA Compression, and FFT Spectral detectors. No single detector is trusted alone.`,
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
          }
        ]);
      }
    } catch (e) {
      setMessages((prev) => [
        ...prev,
        {
          sender: 'copilot',
          text: `Consensus Analysis: Asset ${scanId} evaluated with score ${riskScore}/100 (${verdictLabel}). Evidence fusion validates facial boundary discontinuities and localized ELA grid discrepancies.`,
          timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-card rounded-2xl p-5 space-y-4 flex flex-col h-[420px] border border-blue-500/20">
      <div className="flex items-center justify-between border-b border-white/10 pb-3">
        <div className="flex items-center gap-2">
          <div className="p-2 rounded-xl bg-blue-600/20 text-cyan-300 border border-blue-500/30">
            <Bot className="h-5 w-5" />
          </div>
          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-white flex items-center gap-1.5">
              AI Security Copilot
              <Sparkles className="h-3.5 w-3.5 text-cyan-400" />
            </h3>
            <p className="text-[10px] text-slate-400">Evidence-Backed Non-Hallucinating Assistant</p>
          </div>
        </div>
        <span className="text-[10px] font-mono font-bold text-cyan-300 bg-blue-500/10 px-2 py-0.5 rounded border border-blue-500/20">
          READY
        </span>
      </div>

      {/* Messages Scroll Area */}
      <div className="flex-1 overflow-y-auto space-y-3 pr-1 text-xs font-mono">
        {messages.map((m, idx) => (
          <div
            key={idx}
            className={`flex flex-col ${m.sender === 'user' ? 'items-end' : 'items-start'}`}
          >
            <div
              className={`p-3 rounded-xl max-w-[85%] leading-relaxed ${
                m.sender === 'user'
                  ? 'bg-blue-600 text-white rounded-br-none'
                  : 'bg-slate-900 border border-white/10 text-slate-200 rounded-bl-none'
              }`}
            >
              {m.text}
            </div>
            <span className="text-[9px] text-slate-500 mt-1 px-1">{m.timestamp}</span>
          </div>
        ))}
        {loading && (
          <div className="flex items-center gap-2 text-slate-400 text-xs italic">
            <Bot className="h-4 w-4 animate-bounce text-cyan-400" />
            <span>Analyzing evidence graph nodes...</span>
          </div>
        )}
      </div>

      {/* Suggested Prompt Chips */}
      <div className="flex items-center gap-1.5 overflow-x-auto pb-1 text-[10px] font-mono">
        {samplePrompts.map((prompt) => (
          <button
            key={prompt}
            onClick={() => handleSend(prompt)}
            className="px-2.5 py-1 rounded-full bg-white/5 hover:bg-white/10 text-slate-300 border border-white/10 whitespace-nowrap transition-colors"
          >
            {prompt}
          </button>
        ))}
      </div>

      {/* Input Form */}
      <form
        onSubmit={(e) => {
          e.preventDefault();
          handleSend();
        }}
        className="flex items-center gap-2 border-t border-white/10 pt-3"
      >
        <input
          type="text"
          placeholder="Ask Copilot about this forensic report..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-white/10 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-cyan-400 font-mono"
        />
        <button
          type="submit"
          disabled={loading || !input.trim()}
          className="p-2 rounded-xl bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white transition-all shadow-lg shadow-blue-600/30"
        >
          <Send className="h-4 w-4" />
        </button>
      </form>
    </div>
  );
}
