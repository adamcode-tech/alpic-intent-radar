"""Account scoring: weight x recency decay x engagement, plus a breadth bonus for multi-signal accounts."""
import datetime as dt
import math
from collections import defaultdict


import re

# Alpic sells to teams exposing THEIR product to agents (producer side), not teams consuming MCP inside their own agent.
PRODUCER = re.compile(r"(?i)mcp[-_]?server|docs|llms|skills?|webmcp|directory|connector|server[- ]card|mcp tools?|expose|quickstart")
CONSUMER = re.compile(r"(?i)mcp client|client capabilit|harness|guard|tracing|context doctor|\bdeps?\b|lock|bump|vulnerab")


def surface_factor(s):
    text = f"{s['repo']} {s['title']}"
    if CONSUMER.search(text):
        return 0.5
    return 1.6 if PRODUCER.search(text) else 1.0


def signal_score(s, today):
    age = (today - dt.date.fromisoformat(s["date"])).days
    recency = math.exp(-age / 14)               # half-life ~10 days: "this month" matters
    engagement = 1 + 0.15 * min(s["comments"] + s["reactions"], 10)
    shipped = 1.2 if s["merged"] else 1.0
    return s["weight"] * recency * engagement * shipped * surface_factor(s)


def score_accounts(signals, orgs, today=None, cap=3):
    today = today or dt.date.today()
    acc = defaultdict(lambda: {"signals": [], "score": 0.0, "families": set()})
    seen = defaultdict(int)
    for s in sorted(signals, key=lambda s: -signal_score(s, today)):
        s["score"] = round(signal_score(s, today), 2)
        seen[(s["org"], s["signal_id"])] += 1
        if seen[(s["org"], s["signal_id"])] > cap:   # big orgs open 100s of PRs: count the best 3 per family
            continue
        a = acc[s["org"]]
        a["signals"].append(s)
        a["score"] += s["score"]
        a["families"].add(s["signal_id"])
    ranked = []
    for org, a in acc.items():
        breadth = 1 + 0.35 * (len(a["families"]) - 1)    # several independent signals = real initiative
        a["score"] = round(a["score"] * breadth, 1)
        a["signals"].sort(key=lambda s: -s["score"])
        a["org"] = org
        a.update(orgs.get(org, {"company": org, "domain": ""}))
        a["families"] = sorted(a["families"])
        ranked.append(a)
    ranked.sort(key=lambda a: -a["score"])
    return ranked
