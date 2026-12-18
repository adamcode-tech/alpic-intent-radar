"""Step 2 - Score: repeated, recent scans of a site that has a lot to fix, in a sector Alpic wins."""
from datetime import date, timedelta

from . import config


def excluded(domain):
    for reason, domains in config.EXCLUDE.items():
        if any(domain == d or domain.endswith("." + d) for d in domains):
            return reason
    return None


def score(row, today):
    extra_scans = row["scan_count"] - config.BASELINE_SCANS
    if extra_scans <= 0:
        return 0.0
    age = (today - date.fromisoformat(row["last_scan"])).days
    recency = max(0.0, 1 - age / config.WINDOW_DAYS)
    return round(extra_scans * recency * config.TIER_WEIGHT.get(row["tier"], 1)
                 * config.SECTOR_WEIGHT.get(row["sector"], config.DEFAULT_SECTOR_WEIGHT) * 10, 1)


def why_now(row):
    extra = row["scan_count"] - config.BASELINE_SCANS
    return (f"{row['domain']} was scanned {row['scan_count']} times on Alpic's scanner "
            f"({extra} above the automatic re-scans), last on {row['last_scan']}. Grade {row['tier']} "
            f"({row['score']}/100): someone is testing, fixing and re-testing their agent readiness right now.")


def rank(rows, today):
    kept, dropped = [], []
    for r in rows:
        reason = excluded(r["domain"])
        if reason:
            dropped.append((r, reason))
            continue
        s = score(r, today)
        if s > 0:
            kept.append({**r, "lead_score": s, "why_now": why_now(r)})
    kept.sort(key=lambda r: -r["lead_score"])
    return kept, dropped
