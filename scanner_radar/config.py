"""Settings for the scanner radar (signal D: a company's website is being scanned on scan.alpic.ai)."""

LEADERBOARD_API = "https://scan.alpic.ai/api/leaderboard"   # public, top 100 domains per sector
REPORT_URL = "https://scan.alpic.ai/scans/{scan_id}"
WINDOW_DAYS = 14

# Alpic re-scans its leaderboard on a schedule: most domains sit at exactly this count.
# Only scans ABOVE this baseline are treated as human interest.
BASELINE_SCANS = 4

# Sectors where Alpic already has proof (case studies) or that the test targets (B2B SaaS / DevTools).
SECTOR_WEIGHT = {
    "travel-hospitality": 1.5,      # kiwi.com, Awaze, Novasol, AirHelp, PGA
    "retail-ecommerce": 1.3,        # Snipp
    "finance-payments": 1.2,        # Facile.it (comparison), fintech SaaS
    "sales-marketing": 1.2, "messaging-support": 1.2, "work-collaboration": 1.2,
    "data-bi": 1.2, "developer-platforms": 1.2, "databases": 1.1, "observability": 1.1,
    "identity-access": 1.1, "ai-platforms": 1.1, "property-construction": 1.0,
}
DEFAULT_SECTOR_WEIGHT = 0.6

# Lower tiers have more to fix. S/A sites rarely need help.
TIER_WEIGHT = {"S": 0.2, "A": 0.5, "B": 0.9, "C": 1.0, "D": 1.1, "E": 1.1}

# Never leads: Alpic customers, competitors, and sites that will not buy from a startup.
EXCLUDE = {
    "customer": ["novasol.com", "kiwi.com", "awaze.com", "cottages.com", "airhelp.com", "facile.it",
                 "bitmovin.com", "twelvelabs.io", "touchstream.media", "pga.com", "snipp.com", "clarifeye.ai"],
    "competitor": ["cloudflare.com", "vercel.com", "fly.io", "manufact.com", "mintlify.com", "netlify.com"],
    "not a buyer": ["alpic.ai", "example.com", "wikipedia.org", "google.com", "apple.com", "meta.com",
                    "android.com", "microsoft.com", "amazon.com", "bytedance.com", "tiktok.com", "nvidia.com",
                    "intel.com", "alibaba.com", "bankofamerica.com", "adobe.com", "outlook.com",
                    "telegram.org"],
}
