import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'DeepDetect XAI - Enterprise AI Cybersecurity Platform',
  description: 'Enterprise explainable AI cybersecurity platform for detecting deepfakes, synthetic media, voice clones, phishing URLs, QR scams, and malware.',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-[#060911] text-slate-100 min-h-screen selection:bg-blue-600 selection:text-white">
        {children}
      </body>
    </html>
  );
}
