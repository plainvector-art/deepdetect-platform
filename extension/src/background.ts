// Plasmo Manifest V3 Background Service Worker
chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "deepdetect_scan_link",
    title: "Scan Link with DeepDetect AI",
    contexts: ["link"]
  });

  chrome.contextMenus.create({
    id: "deepdetect_scan_image",
    title: "Analyze Image for Deepfake Manipulation",
    contexts: ["image"]
  });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (info.menuItemId === "deepdetect_scan_link" && info.linkUrl) {
    const response = await fetch("http://localhost:8000/api/v1/scans/url", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: info.linkUrl })
    });
    const result = await response.json();
    if (tab?.id) {
      chrome.tabs.sendMessage(tab.id, { action: "SHOW_RESULT", result });
    }
  }
});
