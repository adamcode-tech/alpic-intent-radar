"""Internal version, for Alpic: run the same pipeline the moment someone submits a URL.

The scanner already knows more than the public leaderboard: the exact scan, the visitor's company
(from the IP, via a reverse-IP tool such as Snitcher, RB2B, or Lusha/Apollo website-visitor tracking),
and, if Alpic adds an optional "email me the fix prompts" step, a work email.

Run:  uvicorn scanner_radar.webhook:app --port 8080
Send: POST /scan-event {"url": "https://example.com", "scan_id": "...", "tier": "C", "score": 61,
                        "visitor_company_domain": "example.com", "email": "jane@example.com"}
"""
from urllib.parse import urlparse

try:
    from fastapi import FastAPI
except ImportError:  # the public pipeline does not need FastAPI
    FastAPI = None

from . import score


def classify(event):
    """Owner (fixing their own site) beats agency (fixing a client's) beats a competitor or a curious visitor."""
    scanned = urlparse(event["url"]).netloc.replace("www.", "")
    visitor = (event.get("visitor_company_domain") or "").replace("www.", "")
    email_domain = (event.get("email") or "@").split("@")[1]
    if scanned and (visitor == scanned or email_domain == scanned):
        return "owner", 3.0
    if visitor or email_domain:
        return "third party (agency, competitor or curious)", 1.0
    return "anonymous", 1.5


def handle(event):
    scanned = urlparse(event["url"]).netloc.replace("www.", "")
    reason = score.excluded(scanned)
    if reason:
        return {"domain": scanned, "action": "ignore", "reason": reason}
    who, weight = classify(event)
    priority = "hot" if who == "owner" and event.get("tier") in ("C", "D", "E") else "warm"
    return {"domain": scanned, "who": who, "weight": weight, "priority": priority,
            "next": ["site.extract", "enrich.contact_for", "push to Attio", "Slack alert if hot"]}


if FastAPI:
    app = FastAPI()

    @app.post("/scan-event")
    def scan_event(event: dict):
        return handle(event)
