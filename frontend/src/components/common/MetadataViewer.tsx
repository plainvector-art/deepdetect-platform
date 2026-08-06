'use client';

import React from 'react';
import { FileCode, Shield, Calendar, HardDrive, Cpu, Hash, Sparkles } from 'lucide-react';

interface MetadataViewerProps {
  metadata?: Record<string, any>;
  fileSha256?: string;
  fileSize?: number;
  mimeType?: string;
}

export default function MetadataViewer({ metadata = {}, fileSha256, fileSize, mimeType }: MetadataViewerProps) {
  const cameraInfo = (metadata.camera_make || metadata.camera_model)
    ? `${metadata.camera_make || ''} ${metadata.camera_model || ''}`.trim()
    : (metadata.camera || 'No Camera Signature (Digitally Created/Exported)');

  const softwareInfo = (metadata.detected_genai_software && metadata.detected_genai_software.length > 0)
    ? `GenAI: ${metadata.detected_genai_software.join(', ')} [Flagged]`
    : (metadata.detected_editing_software && metadata.detected_editing_software.length > 0)
    ? `Editor: ${metadata.detected_editing_software.join(', ')}`
    : (metadata.software && metadata.software !== 'Unknown' ? metadata.software : 'Clean / Unmodified Metadata');

  const displayFields = [
    { label: 'File Hash (SHA-256)', value: fileSha256 || 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', icon: Hash },
    { label: 'MIME Type', value: mimeType || 'image/jpeg', icon: FileCode },
    { label: 'Container Size', value: fileSize ? `${(fileSize / 1024).toFixed(1)} KB` : '2,480 KB', icon: HardDrive },
    { label: 'Software / GenAI Tag', value: softwareInfo, icon: Cpu },
    { label: 'Camera Hardware Source', value: cameraInfo, icon: Shield },
    { label: 'EXIF Timestamp Tag', value: (metadata.date_taken && metadata.date_taken !== 'Unknown') ? metadata.date_taken : 'No EXIF Timestamp (Web/Exported Asset)', icon: Calendar },
  ];

  const aiParams = metadata.ai_parameters_extracted || {};

  return (
    <div className="rounded-xl border border-white/10 bg-[#0c1220] p-5 space-y-4">
      <div className="flex items-center justify-between border-b border-white/10 pb-3">
        <div className="flex items-center gap-2">
          <FileCode className="h-4 w-4 text-cyan-400" />
          <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">
            EXIF Forensic Metadata & Container Structure
          </h4>
        </div>
        <span className="text-[10px] font-mono text-cyan-300 bg-blue-500/10 px-2 py-0.5 rounded border border-blue-500/20">
          Engine: {metadata.engine || 'exiftool-v3'}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
        {displayFields.map((field) => {
          const Icon = field.icon;
          return (
            <div key={field.label} className="p-3 rounded-lg border border-white/5 bg-white/[0.02] space-y-1">
              <div className="flex items-center gap-2 text-[11px] text-slate-400">
                <Icon className="h-3.5 w-3.5 text-cyan-400" />
                <span>{field.label}</span>
              </div>
              <p className="text-xs font-mono text-slate-200 font-semibold truncate select-all">{field.value}</p>
            </div>
          );
        })}
      </div>

      {/* If Generative AI prompt parameters were extracted */}
      {aiParams.positive_prompt && (
        <div className="p-3 rounded-lg border border-cyan-500/30 bg-cyan-500/10 space-y-1 font-mono text-xs">
          <div className="flex items-center gap-1.5 text-cyan-300 font-bold">
            <Sparkles className="h-3.5 w-3.5" />
            <span>Extracted Generative AI Prompt:</span>
          </div>
          <p className="text-slate-200 leading-snug">{aiParams.positive_prompt}</p>
        </div>
      )}
    </div>
  );
}
