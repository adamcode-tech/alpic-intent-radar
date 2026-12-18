"""Signal E: companies hiring to build agents and MCP servers.

Source is pluggable: Youno Cockpit or a lemlist signal agent in production (they watch LinkedIn jobs
under licence), Indeed's API for this demo. Each ad is saved in data/jobs/<id>.md, then:
  classify  producer / agency / internal, with the sentence that proves it
  score     class weight x freshness (ads older than 60 days fade out)
  enrich    the hiring company's decision maker (Lusha buying-group search, cached in data/jobs_enrichment.json)
Usage: python3 run_jobs.py --today 2026-12-17
"""
import argparse
import csv
import json
import re
from datetime import date, datetime
from pathlib import Path

from jobs_radar.classify import WEIGHT, classify

ROOT = Path(__file__).resolve().parent
ADS = ROOT / "data" / "jobs"
ENRICH = ROOT / "data" / "jobs_enrichment.json"
NEXT_STEP = {"producer": "Outbound to the buyer: Alpic builds, hosts and tests the MCP server they are hiring for",
             "agent_product": "Outbound to the product lead: their agents will need to live in ChatGPT/Claude next",
             "agency": "Partnership: the agency builds agents for clients, Alpic can be their MCP platform",
             "internal": "Nurture only: internal tooling, not a product exposed to agents"}


def field(text, name):
    m = re.search(rf"\*\*{name}:\*\*\s*(.+)", text)
    return m.group(1).strip() if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default=str(date.today()))
    today = date.fromisoformat(ap.parse_args().today)
    enrichment = json.loads(ENRICH.read_text()) if ENRICH.exists() else {}
    rows = []
    for path in sorted(ADS.glob("*.md")):
        text = path.read_text()
        kind, proof = classify(text)
        posted = datetime.strptime(field(text, "Posted on"), "%B %d, %Y").date()
        age = (today - posted).days
        score = round(WEIGHT[kind] * max(0.0, 1 - age / 60) * 10, 1)
        company = field(text, "Company")
        buyer = enrichment.get(company, {})
        rows.append({"company": company, "job": text.splitlines()[0].lstrip("# ").strip(),
                     "posted": str(posted), "class": kind, "score": score, "proof": proof,
                     "link": field(text, "View Job URL"), "buyer": buyer.get("name", ""),
                     "buyer_role": buyer.get("role", ""), "buyer_email": buyer.get("email", ""),
                     "buyer_linkedin": buyer.get("linkedin", ""), "next_step": NEXT_STEP.get(kind, "")})
    rows.sort(key=lambda r: -r["score"])
    with (ROOT / "output" / "jobs_leads.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['score']:>5} {r['class']:<9} {r['company']:<16} {r['posted']}  {r['proof'][:110]}")


if __name__ == "__main__":
    main()
