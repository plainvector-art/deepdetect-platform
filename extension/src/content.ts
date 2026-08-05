// Content script listening for scan results
chrome.runtime.onMessage.addListener((message) => {
  if (message.action === "SHOW_RESULT") {
    const { risk_score, risk_level, xai_reasoning } = message.result;
    
    const banner = document.createElement("div");
    banner.style.position = "fixed";
    banner.style.top = "20px";
    banner.style.right = "20px";
    banner.style.zIndex = "999999";
    banner.style.padding = "16px";
    banner.style.borderRadius = "12px";
    banner.style.background = "#090D16";
    banner.style.color = "#FFF";
    banner.style.border = "1px solid #3B82F6";
    banner.style.boxShadow = "0 8px 32px rgba(0,0,0,0.5)";
    banner.style.fontFamily = "sans-serif";
    banner.style.maxWidth = "320px";

    banner.innerHTML = `
      <div style="font-weight: bold; margin-bottom: 4px; color: ${risk_score >= 65 ? '#F43F5E' : '#10B981'};">
        DeepDetect Risk Score: ${risk_score}/100 (${risk_level})
      </div>
      <div style="font-size: 12px; color: #9CA3AF;">
        ${xai_reasoning?.summary || 'Analysis complete.'}
      </div>
    `;

    document.body.appendChild(banner);
    setTimeout(() => banner.remove(), 8000);
  }
});
