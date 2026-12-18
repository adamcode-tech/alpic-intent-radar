#!/usr/bin/env python3
"""Alpic Intent Radar: find the B2B SaaS / DevTool teams investing in agent readiness *this month*.

    GITHUB_TOKEN=... python run.py --top 15
Outputs output/leads.csv, output/leads.json, output/leads.md
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from radar.github import GitHub
from radar.detect import validate_orgs, detect, find_internal_responder, INTERNAL
from radar.score import score_accounts
from radar.enrich import github_person, load_overrides, apply_override, readiness_snapshot
from radar.outreach import opener, channel_plan, SEQUENCE


def pick_contact(gh, account, cfg):
    """Champion = internal person closest to the signal (author of the agent work, or the
    maintainer who answered the agent-failure issue)."""
    for s in account["signals"]:
        if s["author_association"] in INTERNAL:
            return s["author"], s
        responder = find_internal_responder(gh, s, cfg["bot_login_regex"])
        if responder:
            return responder, s
    return None, account["signals"][0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--orgs", default="config/icp_seed_orgs.json")
    ap.add_argument("--signals", default="config/signals.json")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--today", default=None, help="YYYY-MM-DD (for reproducible runs)")
    ap.add_argument("--no-readiness", action="store_true")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    cfg = json.load(open(a.signals))
    gh = GitHub()

    print(f"[1/5] Validating ICP orgs ...")
    orgs = validate_orgs(gh, json.load(open(a.orgs)))
    print(f"      {len(orgs)} valid GitHub orgs")

    print(f"[2/5] Detecting signals (last {cfg['window_days']} days) ...")
    signals = detect(gh, orgs, cfg, today=today)
    json.dump(signals, open("output/raw_signals.json", "w"), indent=1)

    print(f"[3/5] Scoring {len({s['org'] for s in signals})} accounts ...")
    ranked = score_accounts(signals, orgs, today=today, cap=cfg.get('max_signals_per_family', 3))
    # Competitors and existing customers are never leads (config/exclusions.json).
    excluded = {k.lower(): v for k, v in json.load(open('config/exclusions.json')).items() if not k.startswith('_')}
    dropped = [a for a in ranked if str(a.get('org', a.get('account', ''))).lower() in excluded]
    ranked = [a for a in ranked if a not in dropped]
    if dropped:
        print('      excluded:', ', '.join(str(a.get('org', a.get('account'))) for a in dropped))

    print(f"[4/5] Picking champions + enriching ...")
    overrides = load_overrides()
    leads = []
    for acc in ranked:
        if len(leads) >= a.top:
            break
        login, sig = pick_contact(gh, acc, cfg)
        if not login:
            continue
        person = apply_override(github_person(gh, login), overrides)
        lead = {
            "rank": len(leads) + 1,
            "company": acc["company"], "domain": acc.get("domain", ""), "github_org": acc["login"] if "login" in acc else acc["org"],
            "account_score": acc["score"], "signal_families": acc["families"], "n_signals": len(acc["signals"]),
            "person": person,
            "top_signal": sig,
            "other_signals": [{k: s[k] for k in ("signal_id", "title", "url", "date")} for s in acc["signals"] if s is not sig][:4],
            "why_now": sig["why_now_template"] + f" Evidence: {len(acc['signals'])} agent-related PRs/issues in 30 days ({', '.join(acc['families'])}).",
        }
        lead["opener"] = opener(lead)
        lead["channel"] = channel_plan(person)
        if not a.no_readiness:
            lead["readiness"] = readiness_snapshot(lead["domain"])
        leads.append(lead)

    print(f"[5/5] Writing outputs ...")
    json.dump({"generated": today.isoformat(), "sequence": SEQUENCE, "leads": leads}, open("output/leads.json", "w"), indent=1)
    with open("output/leads.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "name", "role", "company", "linkedin", "x", "github", "signal", "signal_link", "signal_date", "why_now", "score", "opener"])
        for l in leads:
            p, s = l["person"], l["top_signal"]
            w.writerow([l["rank"], p["name"], p["role"], l["company"], p.get("linkedin", ""), p.get("x_handle") or "", p["github"],
                        s["signal_label"], s["url"], s["date"], l["why_now"], l["account_score"], l["opener"]])
    with open("output/leads.md", "w") as f:
        f.write(f"# Alpic intent radar, {today}\n\n")
        for l in leads:
            p, s = l["person"], l["top_signal"]
            f.write(f"## {l['rank']}. {p['name']} - {p['role']} @ {l['company']} (score {l['account_score']})\n")
            f.write(f"- Signal: [{s['title']}]({s['url']}) - {s['date']} ({s['signal_id']})\n")
            for o in l["other_signals"]:
                f.write(f"- Also: [{o['title']}]({o['url']}) - {o['date']} ({o['signal_id']})\n")
            f.write(f"- Why now: {l['why_now']}\n- Opener: {l['opener']}\n- Channel: {l['channel']}\n\n")
    print(f"Done: {len(leads)} leads -> output/")


if __name__ == "__main__":
    main()
