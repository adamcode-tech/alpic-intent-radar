"""Step 3 - Read the scanned website: who is behind it and how to reach them.

Only what the company itself publishes: structured data (JSON-LD Organization), contact and legal
pages (in France the "mentions légales" must name the publication director), security.txt,
mailto links and social profiles. Personal addresses that a person did not publish are never guessed.

`extract(pages)` is a pure function over {url: html_or_text}, so the fetching can be done by
requests, a headless browser, or a webhook payload, and the parsing stays testable.
"""
import json
import re
from urllib.parse import urljoin, urlparse

# Pages worth reading after the homepage, in order. First match per family wins.
CANDIDATE_PATHS = ["/mentions-legales", "/legal", "/imprint", "/impressum", "/legal-notice",
                   "/contact", "/about", "/company", "/team", "/.well-known/security.txt"]
LINK_HINT = re.compile(r"mentions[- ]l[ée]gales|legal notice|imprint|impressum|contact|about|à propos|qui sommes|team|équipe", re.I)

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ROLE_MAILBOX = re.compile(r"^(contact|hello|hi|info|sales|partners?|partnerships|press|presse|media|support|"
                          r"help|security|privacy|dpo|legal|team|website|web|marketing|jobs|careers|bonjour|commercial|business|bizdev)\b", re.I)
SOCIAL = {"linkedin": re.compile(r"linkedin\.com/company/[^/?#\"' ]+", re.I),
          "x": re.compile(r"(?:twitter|x)\.com/(?!intent|share|home)[A-Za-z0-9_]{2,15}\b", re.I)}
# Legal notices name a person: "Directeur de la publication : Jane Doe", "Geschäftsführer: ...".
PERSON_IN_LEGAL = re.compile(
    r"(?i:(?:directeur|directrice|responsable)\s+(?:de\s+(?:la\s+)?)?publication|director\s+of\s+(?:the\s+)?publication|publication\s+director"
    r"|gesch[äa]ftsf[üu]hrer(?:in)?|managing\s+director)"
    r"[ \t]*(?i:est|is|:|-|–)?[ \t]*:?[ \t]*(?i:M\.|Mme|Monsieur|Madame|Mr\.?|Mrs\.?|Ms\.?)?[ \t]*"
    r"([A-ZÀ-Ý][a-zà-ÿ\-]+(?:[ \t]+(?:de[ \t]+|d')?[A-ZÀ-Ý][A-Za-zà-ÿ\-]+){1,3})")
# Brand sites are often run by another legal entity: "operated by X SAS", "assuré par Karavel ... SAS", "édité par la société WECASA".
LEGAL_NAME = re.compile(r"(?:operated by (?:the company )?|assuré par |édité par (?:la société )?|published by |raison sociale\s*:\s*)([A-Z][\w&!\.\-]*(?:\s[A-Z][\w&!\.\-]*){0,3})")


def same_site(email, domain):
    host = email.split("@")[1].lower()
    root = ".".join(domain.lower().split(".")[-2:])
    return host == root or host.endswith("." + root)


def json_ld_orgs(html):
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            data = json.loads(block)
        except ValueError:
            continue
        items = data if isinstance(data, list) else data.get("@graph", [data])
        for it in items:
            if isinstance(it, dict) and str(it.get("@type", "")).lower() in ("organization", "corporation", "localbusiness", "travelagency"):
                yield it


def legal_links(html, base):
    """Links on the homepage that point to legal / contact / about pages."""
    for href, text in re.findall(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', html, re.S | re.I):
        label = re.sub(r"<[^>]+>", " ", text)
        if LINK_HINT.search(label) or LINK_HINT.search(href):
            url = urljoin(base, href)
            if urlparse(url).netloc.endswith(urlparse(base).netloc.replace("www.", "")):
                yield url


def extract(domain, pages):
    out = {"domain": domain, "company": "", "legal_name": "", "people": [], "role_emails": [],
           "published_personal_emails": [], "phones": [], "linkedin": "", "x": "", "sources": []}
    for url, html in pages.items():
        for org in json_ld_orgs(html):
            phone = org.get("telephone") or (org.get("contactPoint") or {}).get("telephone") if isinstance(org.get("contactPoint", {}), dict) else org.get("telephone")
            if phone and phone not in out["phones"]:
                out["phones"].append(phone)
            out["company"] = out["company"] or org.get("name", "")
            out["legal_name"] = out["legal_name"] or org.get("legalName", "")
            for link in org.get("sameAs", []) if isinstance(org.get("sameAs"), list) else []:
                if "linkedin.com/company" in link and not out["linkedin"]:
                    out["linkedin"] = link
                if re.search(r"(twitter|x)\.com/", link) and not out["x"]:
                    out["x"] = link
            founders = org.get("founder") or org.get("founders") or []
            for c in founders if isinstance(founders, list) else [founders]:
                if isinstance(c, dict) and c.get("name") and all(p["name"] != c["name"] for p in out["people"]):
                    out["people"].append({"name": c["name"], "role": "Founder", "source": url})
        text = re.sub(r"<[^>]+>", " ", html)
        for m in PERSON_IN_LEGAL.finditer(text):
            name = m.group(1).strip()
            if all(p["name"] != name for p in out["people"]):
                out["people"].append({"name": name, "role": "Named in legal notice (publication director / managing director)", "source": url})
        if not out["legal_name"]:
            m = LEGAL_NAME.search(text)
            if m:
                out["legal_name"] = m.group(1).strip()
        for email in set(EMAIL.findall(html)):
            email = email.lower().rstrip(".")
            if not same_site(email, domain) or email.endswith((".png", ".jpg", ".svg", ".webp")):
                continue
            bucket = "role_emails" if ROLE_MAILBOX.match(email.split("@")[0]) else "published_personal_emails"
            if email not in out[bucket]:
                out[bucket].append(email)
        for key, rx in SOCIAL.items():
            if not out[key]:
                m = rx.search(html)
                if m:
                    out[key] = "https://" + m.group(0)
        out["sources"].append(url)
    return out
