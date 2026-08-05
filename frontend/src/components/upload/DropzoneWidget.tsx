'use client';

import React, { useState } from 'react';
import { FileText, Image, Music, ScanLine, UploadCloud, Video } from 'lucide-react';

interface DropzoneWidgetProps {
  onFileSelect: (file: File) => void;
  isUploading: boolean;
}

const mediaTypes = [
  { label: 'Images', detail: 'JPG, PNG, WEBP', icon: Image, color: 'text-cyan-200' },
  { label: 'Video', detail: 'MP4, MOV', icon: Video, color: 'text-fuchsia-200' },
  { label: 'Audio', detail: 'WAV, MP3', icon: Music, color: 'text-emerald-200' },
  { label: 'Docs', detail: 'PDF, scans', icon: FileText, color: 'text-amber-200' },
];

export const DropzoneWidget: React.FC<DropzoneWidgetProps> = ({ onFileSelect, isUploading }) => {
  const [dragActive, setDragActive] = useState(false);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  const selectFile = (file: File) => {
    setSelectedFile(file);
    onFileSelect(file);
  };

  const handleDrag = (event: React.DragEvent) => {
    event.preventDefault();
    event.stopPropagation();
    setDragActive(event.type === 'dragenter' || event.type === 'dragover');
  };

  const handleDrop = (event: React.DragEvent) => {
    event.preventDefault();
    event.stopPropagation();
    setDragActive(false);
    if (event.dataTransfer.files?.[0]) {
      selectFile(event.dataTransfer.files[0]);
    }
  };

  const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    event.preventDefault();
    if (event.target.files?.[0]) {
      selectFile(event.target.files[0]);
    }
  };

  return (
    <div
      className={`animated-gradient-border rounded-2xl p-[1px] transition duration-300 ${
        dragActive ? 'scale-[1.01]' : 'hover:-translate-y-0.5'
      }`}
      onDragEnter={handleDrag}
      onDragOver={handleDrag}
      onDragLeave={handleDrag}
      onDrop={handleDrop}
    >
      <input
        type="file"
        id="file-upload"
        className="hidden"
        onChange={handleChange}
        accept="image/*,video/*,audio/*,application/pdf"
        disabled={isUploading}
      />
      <label
        htmlFor="file-upload"
        className="block cursor-pointer rounded-2xl bg-slate-950/90 p-6 text-center shadow-2xl shadow-black/30 sm:p-8"
      >
        <div className="mx-auto flex max-w-2xl flex-col items-center justify-center gap-5">
          <div className="relative rounded-2xl bg-gradient-to-br from-cyan-400/15 via-blue-500/15 to-fuchsia-500/15 p-5 text-cyan-100 ring-1 ring-white/10">
            <UploadCloud className="h-12 w-12 animate-float" />
            <ScanLine className="absolute -right-2 -top-2 h-5 w-5 text-amber-200" />
          </div>

          <div className="space-y-2">
            <h3 className="break-all text-2xl font-black text-white">
              {selectedFile ? selectedFile.name : 'Drop evidence for instant triage'}
            </h3>
            <p className="text-sm leading-6 text-slate-400">
              DeepDetect routes each file through the best available forensic stack and returns explainable risk.
            </p>
          </div>

          <div className="grid w-full grid-cols-2 gap-3 sm:grid-cols-4">
            {mediaTypes.map((item) => {
              const Icon = item.icon;
              return (
                <div key={item.label} className="rounded-xl border border-white/10 bg-white/[0.035] p-3">
                  <Icon className={`mx-auto h-5 w-5 ${item.color}`} />
                  <p className="mt-2 text-xs font-bold text-white">{item.label}</p>
                  <p className="mt-1 text-[11px] text-slate-500">{item.detail}</p>
                </div>
              );
            })}
          </div>
        </div>
      </label>
    </div>
  );
};
