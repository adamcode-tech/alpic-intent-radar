"""Step 4 - Enrich: turn the company and the names found on its site into reachable people.

Order of operations (stops as soon as a work email is found):
  1. a person named on the site (legal notice, JSON-LD founder) -> Lusha lookup by name + company
  2. the account's decision maker -> Lusha buying-group search on the domain
  3. fallback -> Clay / Apollo waterfall (not wired here)
  4. nothing personal -> the company's own role mailbox (contact@, hello@) published on the site

The Lusha calls are made through the Lusha MCP in this demo; results are cached in
data/scanner_enrichment.json so the pipeline is reproducible without spending credits again.
"""
import json
from pathlib import Path

CACHE = Path(__file__).resolve().parent.parent / "data" / "scanner_enrichment.json"


def load():
    return json.loads(CACHE.read_text()) if CACHE.exists() else {}


def contact_for(site_info, enrichment):
    """Pick the best person and channel for one account."""
    e = enrichment.get(site_info["domain"], {})
    buyer = e.get("buyer") or {}
    person = site_info["people"][0] if site_info["people"] else {}
    if buyer.get("email"):
        return buyer["name"], buyer["role"], buyer["email"], buyer.get("linkedin", ""), "Lusha (decision maker)"
    if person:
        return person["name"], person["role"], "", e.get("site_person_linkedin", ""), "Company website (" + person["source"] + ")"
    if buyer:
        return buyer["name"], buyer["role"], "", buyer.get("linkedin", ""), "Lusha (decision maker)"
    mailbox = (site_info["role_emails"] or [""])[0]
    return "", "", mailbox, site_info["linkedin"], "Company website (role mailbox)"
