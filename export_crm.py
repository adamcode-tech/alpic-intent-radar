"""Build the file that feeds the CRM: output/crm_import.csv

One row per person to contact, in the column names Attio's CSV import maps directly
(People object, with the company and the signal as extra attributes). Sources, all produced by run_all.py:
  output/leads.csv           signal A, today's run (B2B SaaS / DevTool teams)
  output/skybridge_leads.csv signal B (Skybridge users)
  output/scanner_leads.csv   signal D (sites tested on scan.alpic.ai)
  output/jobs_leads.csv      signal E (job ads), producer and agent_product only
Known contacts (champion + buyer, verified emails) come from data/account_contacts.json.
The same person or company met twice is kept once, with the hottest signal.
In production this file is replaced by a POST of each row to the Clay table / Attio API.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
CONTACTS = json.loads((ROOT / "data" / "account_contacts.json").read_text())
EXCLUDED = {k.lower() for k in json.loads((ROOT / "config" / "exclusions.json").read_text()) if not k.startswith("_")}
COLUMNS = ["first_name", "last_name", "email", "job_title", "company_name", "company_domain", "linkedin",
           "lead_role", "signal_type", "signal", "signal_link", "signal_date", "why_now", "priority", "status"]
PRIORITY = {"B": 1, "D": 2, "A": 3, "E": 4}   # Skybridge users first, then scanner, then GitHub, then jobs


def read(name):
    path = OUT / name
    return list(csv.DictReader(path.open())) if path.exists() else []


def split(full):
    parts = (full or "").strip().split(" ", 1)
    return (parts[0], parts[1]) if len(parts) == 2 and not full.startswith("@") else (full or "", "")


def row(name, title, company, signal_type, sig, link, date, why, email="", linkedin="", domain="", lead_role="champion"):
    first, last = split(name)
    return {"first_name": first, "last_name": last, "email": email, "job_title": title, "company_name": company,
            "company_domain": domain, "linkedin": linkedin, "lead_role": lead_role, "signal_type": signal_type,
            "signal": sig, "signal_link": link, "signal_date": date, "why_now": why,
            "priority": PRIORITY[signal_type], "status": "To review"}


def known(company):
    """Verified champion / buyer for an account, matched loosely on the company name."""
    key = company.lower().replace("-io", "").replace("hq", "").replace("database", "")
    for name, acc in CONTACTS.items():
        if name.startswith("_"):
            continue
        if name.lower().replace(".", "") in key or key in name.lower():
            return name, acc
    return None, {}


def main():
    rows = []
    for r in read("leads.csv"):                                     # signal A, fresh
        if r["company"].lower() in EXCLUDED:
            continue
        name, acc = known(r["company"])
        ch = acc.get("champion", {})
        rows.append(row(r["name"], r["role"], name or r["company"], "A", r["signal"], r["signal_link"], r["signal_date"],
                        r["why_now"], ch.get("email", "") if ch.get("name") == r["name"] else "", r["linkedin"] or r["github"]))
        buyer = acc.get("buyer", {})
        if buyer.get("name"):
            rows.append(row(buyer["name"], buyer["role"], name, "A", r["signal"], r["signal_link"], r["signal_date"],
                            r["why_now"], buyer.get("email", ""), buyer.get("linkedin", ""), lead_role="buyer"))
    for r in read("skybridge_leads.csv"):                           # signal B
        rows.append(row(r["name"], r["role"], r["company"], "B", r["signal"], r["signal_link"], r["signal_date"],
                        r["why_now"], r["work_email"], r["linkedin"] or r["x"] or r["github"]))
    for r in read("scanner_leads.csv"):                             # signal D, only sites we could read
        if r["name"] or r["email"] or r["company_mailbox"]:
            rows.append(row(r["name"], r["role"], r["company"], "D", r["signal"], r["signal_link"], r["signal_date"],
                            r["why_now"], r["email"] or r["company_mailbox"], r["linkedin"], r["domain"],
                            "buyer" if r["email"] else "champion"))
    for r in read("jobs_leads.csv"):                                # signal E, real buying intent only
        if r["class"] in ("producer", "agent_product") and float(r["score"]) > 0:   # ads older than 60 days drop out
            rows.append(row(r["buyer"], r["buyer_role"], r["company"], "E", f"Job ad: {r['job']} ({r['class']})",
                            r["link"], r["posted"], r["proof"], r["buyer_email"], r["buyer_linkedin"], lead_role="buyer"))

    seen, unique = set(), []
    for r in sorted(rows, key=lambda r: (r["priority"], r["signal_date"]), reverse=False):
        key = (r["first_name"] + r["last_name"]).lower() or r["company_name"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(r)
    with (OUT / "crm_import.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(unique)
    with_email = sum(1 for r in unique if r["email"])
    print(f"{len(unique)} contacts -> output/crm_import.csv ({with_email} with an email, the rest to enrich in Clay)")


if __name__ == "__main__":
    main()
