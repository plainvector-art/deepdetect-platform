import re
from urllib.parse import urlparse
from typing import Dict, Any
from app.ai.base import BaseDetector

class URLPatternScanner(BaseDetector):
    """
    URL Pattern & Phishing Heuristic Engine.
    Inspects typosquatting Levenshtein edit distance, suspicious TLD extensions, numeric substitutions,
    and direct IP host structures.
    """

    TRUSTED_DOMAINS = ["google.com", "microsoft.com", "apple.com", "github.com", "amazon.com", "paypal.com", "bankofamerica.com"]
    SUSPICIOUS_TLDS = [".xyz", ".top", ".club", ".online", ".work", ".info", ".cn", ".kim", ".click"]

    @property
    def name(self) -> str:
        return "URL Pattern & Phishing Forensic Scanner"

    @staticmethod
    def _levenshtein_distance(s1: str, s2: str) -> int:
        """Compute edit distance between two domain strings."""
        if len(s1) < len(s2):
            return URLPatternScanner._levenshtein_distance(s2, s1)
        if len(s2) == 0:
            return len(s1)

        previous_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        return previous_row[-1]

    async def analyze(self, url: str, **kwargs) -> Dict[str, Any]:
        if not url:
            return {"threat_intel_score": 0.0, "error": "Invalid URL", "execution_mode": "failed"}

        try:
            parsed = urlparse(url if url.startswith(("http://", "https://")) else f"http://{url}")
            domain = parsed.netloc.lower() or parsed.path.lower()
            clean_domain = domain.split(':')[0]

            indicators = []
            score = 0.05

            # 1. TLD Check
            for tld in self.SUSPICIOUS_TLDS:
                if clean_domain.endswith(tld):
                    score += 0.35
                    indicators.append(f"Domain utilizes high-risk TLD extension ({tld})")
                    break

            # 2. Typosquatting Check via Levenshtein Distance
            for trusted in self.TRUSTED_DOMAINS:
                dist = self._levenshtein_distance(clean_domain, trusted)
                if 1 <= dist <= 2 and clean_domain != trusted:
                    score += 0.45
                    indicators.append(f"Typosquatting spoofing attempt detected targeting '{trusted}' (edit distance={dist})")
                    break

            # 3. Numeric substitutions check
            digits_in_domain = len(re.findall(r'\d', clean_domain))
            if digits_in_domain >= 2:
                score += 0.25
                indicators.append("Domain contains suspicious numeric substitutions")

            # 4. Direct IP address host check
            if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', clean_domain):
                score += 0.45
                indicators.append("URL targets raw IP address instead of registered domain name")

            final_score = round(min(1.0, score), 3)

            return {
                "threat_intel_score": final_score,
                "domain": clean_domain,
                "scheme": parsed.scheme or "http",
                "indicators": indicators,
                "is_phishing_suspect": final_score >= 0.50,
                "execution_mode": "pattern-heuristic"
            }
        except Exception as e:
            return {"threat_intel_score": 0.0, "error": str(e), "execution_mode": "fallback-error"}


# Backward compatible alias for pipeline imports
URLScanner = URLPatternScanner
