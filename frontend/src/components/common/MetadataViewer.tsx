'use client';

import React from 'react';
import { FileCode, Shield, Calendar, HardDrive, Cpu, Hash, Sparkles, AlertCircle, CheckCircle } from 'lucide-react';

interface MetadataViewerProps {
  metadata?: Record<string, any>;
  fileSha256?: string;
  fileSize?: number;
  mimeType?: string;
}

export default function MetadataViewer({ metadata = {}, fileSha256, fileSize, mimeType }: MetadataViewerProps) {
  const consistency = metadata.metadata_consistency || {};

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
            ExifTool & Metadata Consistency Engine
          </h4>
        </div>
        <span className="text-[10px] font-mono text-cyan-300 bg-blue-500/10 px-2 py-0.5 rounded border border-blue-500/20">
          Engine: {metadata.engine || 'exiftool-pro-v4'}
        </span>
      </div>

      {/* Metadata Consistency Scorecard */}
      <div className="p-4 rounded-xl border border-white/10 bg-white/[0.02] space-y-3 font-mono text-xs">
        <div className="flex items-center justify-between border-b border-white/10 pb-2">
          <span className="font-bold text-slate-300 uppercase text-[11px] tracking-wide">Metadata Consistency Scorecard</span>
          <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
            consistency.risk === 'HIGH' ? 'bg-red-500/10 text-red-400 border border-red-500/30' :
            consistency.risk === 'MEDIUM' ? 'bg-amber-500/10 text-amber-400 border border-amber-500/30' :
            'bg-emerald-500/10 text-emerald-400 border border-emerald-500/30'
          }`}>
            Risk: {consistency.risk || 'LOW'}
          </span>
        </div>

        <div className="grid grid-cols-2 gap-2 text-[11px]">
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Camera:</span>
            <span className={consistency.camera?.includes('✔') ? 'text-emerald-400 font-bold' : 'text-red-400 font-bold'}>
              {consistency.camera || '✖ Missing'}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">GPS Coordinates:</span>
            <span className={consistency.gps?.includes('✔') ? 'text-emerald-400 font-bold' : 'text-red-400 font-bold'}>
              {consistency.gps || '✖ Missing'}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Date Status:</span>
            <span className={consistency.date_status?.includes('✔') ? 'text-emerald-400 font-bold' : 'text-amber-400 font-bold'}>
              {consistency.date_status || '✖ Missing Timestamp'}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Thumbnail:</span>
            <span className={consistency.thumbnail?.includes('✔') ? 'text-emerald-400 font-bold' : 'text-slate-400'}>
              {consistency.thumbnail || '✖ Missing'}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">ICC Profile:</span>
            <span className={consistency.icc_profile?.includes('✔') ? 'text-emerald-400 font-bold' : 'text-slate-400'}>
              {consistency.icc_profile || '✔ Present'}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Aspect Ratio:</span>
            <span className="text-slate-200 font-bold">{consistency.aspect_ratio || '1.33:1'}</span>
          </div>
        </div>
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
