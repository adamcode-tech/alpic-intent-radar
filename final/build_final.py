"""Merge the two signals into one ranked lead list.

Signal A (account, module 1, `run.py`): a B2B SaaS / DevTool company ships or breaks an
agent-facing surface this month (MCP server, llms.txt, agent skills, WebMCP, agent-failure issues).
  -> proves the COMPANY needs Alpic (budget + owner + timing).

Signal B (champion, module 2, `run_skybridge.py`): someone uses Skybridge, Alpic's own
open-source framework, and is blocked.
  -> proves a PERSON already knows Alpic. Only kept here when their company fits the ICP
     (B2B SaaS / DevTool). The others stay in output/skybridge_leads.csv as PLG / partner leads.

Each lead pairs the champion (closest to the signal) with the buyer (decision maker) when known.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "output" / "leads_curated.md"
SKYBRIDGE = ROOT / "output" / "skybridge_leads.csv"
CONTACTS = json.loads((ROOT / "data" / "account_contacts.json").read_text())

# Skybridge leads whose company is in the ICP (B2B SaaS / DevTool). Decided by hand from Lusha firmographics.
SKYBRIDGE_ICP = {"Baptiste Fernandez": "Tessl", "Marcel-Felix Krause": "Yavio"}

# Accounts that do not need Alpic: they host MCP servers themselves, so they compete with Alpic Cloud.
EXCLUDED = {
    "Vercel": "competitor: hosts MCP servers (mcp-handler, AI SDK); signal author is not even an employee",
    "Fly.io": "competitor: cloud platform that hosts MCP servers itself",
}

SEQUENCE = ("D0 GitHub: useful comment on the signal (no pitch) | D1 LinkedIn connect, no note | "
            "D2 email to champion + free Agent Readiness report on their domain | D4 LinkedIn DM with the failing agent trace | "
            "D5 email to buyer: 3 lines, the business stake + champion cc'd once he replied | D9 email proof (case study) | D14 breakup")

LINK = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\((https?://[^)]+)\)")  # allows "[MCP] title" inside the link text
DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def account_signals():
    """Parse the hand-reviewed account table (module 1 output)."""
    for line in CURATED.read_text().splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 6 or not cells[0].isdigit():
            continue
        _, _, _, company, signal, why = cells
        link = LINK.search(signal)
        date = DATE.search(signal)
        yield {"company": company, "signal_type": "A - account ships/breaks an agent surface",
               "signal": link.group(1) if link else signal, "signal_link": link.group(2) if link else "",
               "signal_date": date.group(1) if date else "", "why_now": why}


def skybridge_signals():
    with SKYBRIDGE.open() as f:
        for row in csv.DictReader(f):
            company = SKYBRIDGE_ICP.get(row["name"])
            if company:
                yield {"company": company, "signal_type": "B - champion blocked on Skybridge (Alpic OSS)",
                       "signal": row["signal"], "signal_link": row["signal_link"],
                       "signal_date": row["signal_date"], "why_now": row["why_now"]}


def to_row(sig):
    acc = CONTACTS.get(sig["company"], {})
    ch, buyer = acc.get("champion", {}), acc.get("buyer", {})
    reachable = bool(ch.get("email") or buyer.get("email"))
    return {
        "company": sig["company"], "segment": acc.get("segment", ""),
        "name": ch.get("name", ""), "role": ch.get("role", ""),
        "email": ch.get("email", ""), "linkedin": ch.get("linkedin", "") or ch.get("x", ""),
        "buyer": buyer.get("name", ""), "buyer_role": buyer.get("role", ""),
        "buyer_email": buyer.get("email", ""), "buyer_linkedin": buyer.get("linkedin", ""),
        "signal_type": sig["signal_type"], "signal": sig["signal"],
        "signal_link": sig["signal_link"], "signal_date": sig["signal_date"],
        "why_now": sig["why_now"],
        "channel": "Email + LinkedIn" if reachable else "LinkedIn / X + GitHub",
        "sequence": SEQUENCE,
        "_demote": acc.get("demote", False), "_reachable": reachable,
    }


def main():
    signals = list(account_signals()) + list(skybridge_signals())
    rows = [to_row(s) for s in signals if s["company"] not in EXCLUDED]
    for company, reason in EXCLUDED.items():
        print(f"excluded {company}: {reason}")
    # Order: keep the signal ranking, but push down accounts with no verified employee, then those with no email.
    rows.sort(key=lambda r: (r["_demote"], not r["_reachable"]))
    out = ROOT / "output"
    cols = [k for k in rows[0] if not k.startswith("_")]
    with (out / "final_leads.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rank"] + cols, extrasaction="ignore")
        w.writeheader()
        for i, r in enumerate(rows, 1):
            w.writerow({"rank": i, **r})
    with (out / "final_leads.md").open("w") as f:
        f.write("# Alpic: hottest agent-readiness leads (B2B SaaS / DevTool)\n\n")
        f.write("| # | Company | Champion (role) | Buyer (role) | Signal | Date | Contact |\n|---|---|---|---|---|---|---|\n")
        for i, r in enumerate(rows, 1):
            buyer = f"{r['buyer']} ({r['buyer_role']})" if r["buyer"] else "-"
            contact = r["email"] or r["buyer_email"] or r["linkedin"] or "-"
            f.write(f"| {i} | {r['company']} | {r['name']} ({r['role']}) | {buyer} | "
                    f"[{r['signal_type'][0]}] [{r['signal'][:70]}]({r['signal_link']}) | {r['signal_date']} | {contact} |\n")
    print(f"{len(rows)} leads -> output/final_leads.csv, output/final_leads.md")


if __name__ == "__main__":
    main()
