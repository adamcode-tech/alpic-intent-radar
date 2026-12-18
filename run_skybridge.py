#!/usr/bin/env python3
"""Skybridge lead radar: turn people who struggle with Alpic's open-source framework into leads.

    GITHUB_TOKEN=... python run_skybridge.py --top 10

Pipeline:  collect (issues + PRs + public dependents)  ->  score (pain tiers)
           ->  identity (public profile, optional B2B enrichment)  ->  report (CSV + Markdown)
"""
import argparse
import datetime as dt
import json
import os

from skybridge_radar import collect, score, identity, report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--today", help="YYYY-MM-DD, for reproducible runs")
    ap.add_argument("--enrichment", default="data/enrichment.json",
                    help="verified title / work email from Apollo or Clay, keyed by GitHub login")
    ap.add_argument("--refresh", action="store_true", help="ignore the cache and call the GitHub API again")
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()

    # 1. Collect
    if args.refresh and os.path.exists("data/skybridge_raw.json"):
        os.remove("data/skybridge_raw.json")
    signals = collect.collect(today)
    dependents = collect.load_dependents()
    print(f"[collect] {len(signals)} external issues/PRs, {len(dependents)} public dependents")

    # 2. Score: hottest signal per person, then the cooler 'dependent' tier
    best, excluded = score.best_signal_per_person(signals, today)
    for dep in score.dependent_signals(dependents, today):
        best.setdefault(dep["login"], dep)
    ranked = sorted(best.values(), key=lambda lead: -lead["score"])
    print(f"[score]   {len(ranked)} people scored, {len(excluded)} signals excluded on purpose")

    # 3. Identity
    store = identity.ProfileStore()
    enrichment = json.load(open(args.enrichment)) if os.path.exists(args.enrichment) else None
    people = [(lead, identity.resolve(lead["login"], store, enrichment)) for lead in ranked]
    # A lead is usable only if we know who they are AND how to reach them through a channel they published.
    usable = [(l, p) for l, p in people if p["company"] != "(not on profile)" or p["contact"] or p["x"]]
    unresolved = [p["github"] for l, p in people if (l, p) not in usable]
    leads = usable[:args.top]
    print(f"[identity] {len(usable)} usable leads, {len(unresolved)} to identify manually: {', '.join(unresolved)}")

    # 4. Report
    os.makedirs("output", exist_ok=True)
    data = report.write(leads, excluded, "output/skybridge_leads.csv", "output/skybridge_leads.md", today)
    for r in data:
        print(f"  #{r['rank']:>2} {r['score']:>3}  {r['name'][:24]:<24} {r['signal_date']}  {r['signal'][:70]}")


if __name__ == "__main__":
    main()
