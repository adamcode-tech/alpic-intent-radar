"""Signal D: companies testing their website on Alpic's agent-readiness scanner.

  collect   public leaderboard (or Alpic's own scan events, see scanner_radar/webhook.py)
  score     scans above the automatic baseline, recency, grade, sector fit, exclusions
  site      read the scanned site: brand, legal entity, named people, role mailboxes, socials
  enrich    Lusha: the named person, then the decision maker
  report    output/scanner_leads.csv and .md

Usage: python3 run_scanner.py [--refresh] [--today 2026-12-17] [--top 15]
"""
import argparse
import csv
import json
from datetime import date
from pathlib import Path

from scanner_radar import collect, config, enrich, score, site

ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "data" / "site_pages"     # site snapshots (fetched by a browser or requests)


def site_info(domain):
    path = PAGES / f"{domain}.json"
    if not path.exists():
        return None
    return site.extract(domain, json.loads(path.read_text())["pages"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--today", default=str(date.today()))
    ap.add_argument("--top", type=int, default=15)
    args = ap.parse_args()

    leads, dropped = score.rank(collect.load(refresh=args.refresh), date.fromisoformat(args.today))
    enrichment = enrich.load()
    rows = []
    for lead in leads[: args.top]:
        info = site_info(lead["domain"])
        name = role = email = linkedin = source = ""
        if info:
            name, role, email, linkedin, source = enrich.contact_for(info, enrichment)
        rows.append({
            "rank": len(rows) + 1, "lead_score": lead["lead_score"], "domain": lead["domain"],
            "company": (info or {}).get("company") or lead["name"], "legal_entity": (info or {}).get("legal_name", ""),
            "sector": lead["sector"], "name": name, "role": role, "email": email, "linkedin": linkedin,
            "contact_source": source or "not enriched yet (site not read)",
            "company_mailbox": ", ".join((info or {}).get("role_emails", [])),
            "signal": f"{lead['scan_count']} scans on scan.alpic.ai, grade {lead['tier']} ({lead['score']}/100)",
            "signal_link": config.REPORT_URL.format(scan_id=lead["scan_id"]), "signal_date": lead["last_scan"],
            "why_now": lead["why_now"],
        })
    out = ROOT / "output"
    with (out / "scanner_leads.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with (out / "scanner_leads.md").open("w") as f:
        f.write(f"# Signal D: sites being tested on Alpic's scanner ({args.today})\n\n")
        f.write("| # | Company | Person (role) | Contact | Signal | Last scan |\n|---|---|---|---|---|---|\n")
        for r in rows:
            person = f"{r['name']} ({r['role']})" if r["name"] else "-"
            contact = r["email"] or r["company_mailbox"] or r["linkedin"] or "-"
            f.write(f"| {r['rank']} | {r['company']} ({r['domain']}) | {person} | {contact} | "
                    f"[{r['signal']}]({r['signal_link']}) | {r['signal_date']} |\n")
        f.write("\nExcluded: " + ", ".join(f"{r['domain']} ({why})" for r, why in dropped) + "\n")
    print(f"{len(leads)} scored, {len(dropped)} excluded, top {len(rows)} -> output/scanner_leads.csv")
    for r in rows[:10]:
        print(f"#{r['rank']:>2} {r['lead_score']:>6} {r['domain']:<22} {r['name'] or '-':<20} {r['email'] or r['company_mailbox'] or '-'}")


if __name__ == "__main__":
    main()
