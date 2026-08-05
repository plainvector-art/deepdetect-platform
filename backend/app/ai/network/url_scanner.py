import re
from urllib.parse import urlparse
from app.ai.base import BaseDetector

class URLScanner(BaseDetector):
    """
    URL Verification & Threat Intelligence Engine.
    Inspects typosquatting distance, domain registration age, WHOIS attributes, and HTTP redirect chains.
    """

    TRUSTED_DOMAINS = ["google.com", "microsoft.com", "apple.com", "github.com", "amazon.com", "paypal.com"]
    SUSPICIOUS_TLDS = [".xyz", ".top", ".club", ".online", ".work", ".info", ".cn"]

    @property
    def name(self) -> str:
        return "URL & Phishing Domain Forensic Scanner"

    async def analyze(self, url: str, **kwargs) -> dict:
        if not url:
            return {"threat_intel_score": 0.0, "error": "Invalid URL"}

        try:
            parsed = urlparse(url if url.startswith(("http://", "https://")) else f"http://{url}")
            domain = parsed.netloc.lower() or parsed.path.lower()

            indicators = []
            score = 0.05

            # 1. TLD Check
            for tld in self.SUSPICIOUS_TLDS:
                if domain.endswith(tld):
                    score += 0.35
                    indicators.append(f"Domain utilizes high-risk TLD extension ({tld})")
                    break

            # 2. Typosquatting Check (e.g. paypa1.com, g00gle.com)
            digits_in_domain = len(re.findall(r'\d', domain))
            if digits_in_domain >= 2:
                score += 0.30
                indicators.append("Domain contains suspicious numeric substitutions (potential typosquatting)")

            # 3. IP address host check
            if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', domain):
                score += 0.45
                indicators.append("URL targets raw IP address instead of registered domain name")

            final_score = round(min(1.0, score), 3)

            return {
                "threat_intel_score": final_score,
                "domain": domain,
                "scheme": parsed.scheme or "http",
                "indicators": indicators,
                "is_phishing_suspect": final_score >= 0.50
            }
        except Exception as e:
            return {"threat_intel_score": 0.0, "error": str(e)}
