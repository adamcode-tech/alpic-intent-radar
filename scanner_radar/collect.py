"""Step 1 - Collect: which company websites are being scanned on Alpic's scanner right now.

Two entry points:
- public (what an outsider can see): the leaderboard API lists, per sector, the domains people scan,
  with their scan count, last scan date, grade and report id.
- internal (what Alpic sees): every scan event, sent by a webhook (see webhook.py). Same downstream steps.
"""
import json
import urllib.request
from pathlib import Path

from . import config

CACHE = Path(__file__).resolve().parent.parent / "data" / "scanner_leaderboard.json"


def _get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read())


def fetch_leaderboard():
    """All non-curated domains across sectors (curated = picked by Alpic, not scanned by visitors)."""
    base = _get(config.LEADERBOARD_API)
    entries = {e["domain"]: e for e in base["entries"]}
    for s in base["sectors"]:
        for e in _get(f"{config.LEADERBOARD_API}?sector={s['sector']}")["entries"]:
            entries[e["domain"]] = e
    return [{"domain": e["domain"], "name": e.get("name", ""), "scan_count": e["scanCount"],
             "last_scan": e["collectedAt"][:10], "tier": e["tier"], "score": round(e["score"]),
             "sector": e["sector"], "listing": e["listing"], "scan_id": e["scanId"]}
            for e in entries.values() if e["listing"] != "curated"]


def load(refresh=False):
    """Use the cache unless asked to refresh (the scheduled job refreshes)."""
    if refresh or not CACHE.exists():
        CACHE.write_text(json.dumps(fetch_leaderboard(), indent=1, ensure_ascii=False))
    return json.loads(CACHE.read_text())
