import React from 'react';

export default function ExtensionPopup() {
  return (
    <div style={{ width: 300, padding: 16, background: '#090D16', color: '#FFF', fontFamily: 'sans-serif' }}>
      <h2 style={{ fontSize: 16, fontWeight: 'bold', margin: '0 0 8px 0', color: '#3B82F6' }}>
        DeepDetect AI Extension
      </h2>
      <p style={{ fontSize: 12, color: '#9CA3AF', margin: 0 }}>
        Right-click any image or link on web pages to run real-time deepfake and phishing scam forensic scans.
      </p>
    </div>
  );
}
