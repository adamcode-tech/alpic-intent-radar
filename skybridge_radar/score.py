"""Step 2 - Score: put each signal in a pain tier, then keep each person's hottest signal."""
import datetime as dt
import re

from . import config

# Signals that are never leads, whatever their tier.
NOT_A_LEAD = [
    (r"(?i)security report|vulnerability disclosure", "security report, handled by the security process"),
    (r"(?i)add .+ as a deploy target|deploy to (?!alpic)\w+", "promotes another hosting platform (competitor)"),
]
DELETED_USERS = {"ghost"}  # GitHub's placeholder for deleted accounts

# Accounts that are not prospects, with the reason (kept visible in the report).
EXCLUDED_ACCOUNTS = {
    "MCPJam": "competitor (MCP testing tool)",
    "bitmovin": "already an Alpic customer (upsell, not a new lead)",
}


def tier_of(signal):
    """First pain tier whose kind, state and pattern all match the signal."""
    for tier in config.PAIN_TIERS:
        text = signal["title"] if tier.get("match_on") == "title" else f"{signal['title']}\n{signal['body']}"
        if tier["kind"] != signal["kind"]:
            continue
        if tier["state"] and tier["state"] != signal["state"]:
            continue
        if tier["pattern"] and not re.search(tier["pattern"], text):
            continue
        return tier
    return None


def exclusion_reason(signal):
    if signal["login"] in DELETED_USERS:
        return "deleted account"
    if signal["login"] in EXCLUDED_ACCOUNTS:
        return EXCLUDED_ACCOUNTS[signal["login"]]
    for pattern, reason in NOT_A_LEAD:
        if re.search(pattern, signal["title"]):
            return reason
    return None


def score_signal(signal, today):
    tier = tier_of(signal)
    if tier is None:
        return None
    age = (today - dt.date.fromisoformat(signal["date"])).days
    score = tier["score"]
    score += config.RECENT_BONUS if age <= config.RECENT_DAYS else 0
    score += min(signal["comments"] * config.ENGAGEMENT_BONUS_PER_COMMENT, config.ENGAGEMENT_CAP)
    return {**signal, "tier": tier["id"], "tier_label": tier["label"], "why_now": tier["why_now"], "score": score}


def best_signal_per_person(signals, today):
    """One lead per GitHub user: their hottest signal, plus how many signals they have."""
    best, counts, excluded = {}, {}, []
    for signal in signals:
        reason = exclusion_reason(signal)
        if reason:
            excluded.append((signal["login"], signal["url"], reason))
            continue
        scored = score_signal(signal, today)
        if scored is None:
            continue
        login = scored["login"]
        counts[login] = counts.get(login, 0) + 1
        if login not in best or scored["score"] > best[login]["score"]:
            best[login] = scored
    for login, lead in best.items():
        lead["n_signals"] = counts[login]
    return best, excluded


def dependent_signals(dependents, today):
    """Cooler tier: public repos that use Skybridge (usage, no visible pain)."""
    return [{
        "kind": "dependent", "login": d["owner"], "title": f"Public app {d['owner']}/{d['repo']} built on Skybridge",
        "url": f"https://github.com/{d['owner']}/{d['repo']}", "date": d.get("date", today.isoformat()),
        "state": "n/a", "comments": 0, "tier": "public_dependent", "tier_label": "Ships a public app on Skybridge",
        "why_now": config.DEPENDENT_WHY_NOW, "score": config.DEPENDENT_SCORE + min(d.get("stars", 0), 10),
        "n_signals": 1,
    } for d in dependents if d["owner"].lower() != "alpic-ai" and d["owner"] not in EXCLUDED_ACCOUNTS]
