"""People + account enrichment.

1. GitHub profile (always): name, bio, company, blog, X handle.
2. Role inference from bio.
3. Optional: overrides file filled by a people-data provider (Crustdata / Apollo / Clay) with
   the verified LinkedIn title + URL. The provider call is kept outside the core loop so the
   pipeline runs free on GitHub alone and only pays for enrichment on the shortlisted leads.
"""
import json
import os
import re
import urllib.request

ROLE_PATTERNS = [
    (r"(?i)\b(founder|co-?founder|ceo|cto)\b", "Founder / exec"),
    (r"(?i)\b(vp|head|director)\b.{0,30}\b(eng|engineering|platform|product|devrel|developer|dx|docs)", "Head / VP"),
    (r"(?i)devrel|developer relations|developer advocate|dev advocate", "Developer Relations"),
    (r"(?i)developer experience|\bdx\b", "Developer Experience"),
    (r"(?i)docs|documentation|technical writ", "Docs / Technical writing"),
    (r"(?i)product manager|\bpm\b|product", "Product"),
    (r"(?i)\b(ai|ml|llm|agent)s?\b.{0,20}(engineer|lead)", "AI engineer"),
    (r"(?i)staff|principal|senior|lead", "Senior / staff engineer"),
    (r"(?i)engineer|developer|swe", "Engineer"),
]


def infer_role(bio):
    for pat, role in ROLE_PATTERNS:
        if bio and re.search(pat, bio):
            return role
    return "Engineer (inferred from repo activity)"


def github_person(gh, login):
    u = gh.user(login) or {}
    bio = " ".join(filter(None, [u.get("bio"), u.get("company")]))
    name = u.get("name") or (gh.commit_name(login) if not u else None) or login
    return {
        "github": login,
        "name": name,
        "bio": (u.get("bio") or "").strip(),
        "company_field": (u.get("company") or "").strip(),
        "location": u.get("location") or "",
        "x_handle": u.get("twitter_username"),
        "website": u.get("blog") or "",
        "role": infer_role(bio),
        "role_source": "github_bio",
        "linkedin": "",
    }


def load_overrides(path="config/enrichment_overrides.json"):
    return json.load(open(path)) if os.path.exists(path) else {}


def apply_override(person, overrides):
    o = overrides.get(person["github"].lower())
    if o:
        person.update({k: v for k, v in o.items() if v})
        person["role_source"] = o.get("source", "provider")
    return person


# ---------- agent-readiness quick check (static, ~1s per domain) ----------
PROBES = {
    "llms_txt": "/llms.txt",
    "mcp_server_card": "/.well-known/mcp/server-card.json",
    "agent_skills": "/.well-known/agent-skills/index.json",
}


def _status(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": "alpic-intent-radar", **({"Accept": accept} if accept else {})})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.status, r.headers.get("Content-Type", "")
    except Exception as e:  # network blocked, 404, TLS...
        return getattr(e, "code", None), ""


def readiness_snapshot(domain):
    """Cheap static snapshot used as a talking point (Alpic's scanner does the real 84 checks)."""
    if not domain:
        return {"checked": False}
    hosts = [domain] + ([f"docs.{domain.split('/')[0].removeprefix('www.')}"] if "docs" not in domain else [])
    snap = {"checked": True}
    for name, path in PROBES.items():
        snap[name] = any((_status(f"https://{h}{path}")[0] == 200) for h in hosts)
    code, ctype = _status(f"https://{hosts[-1]}", accept="text/markdown")
    snap["markdown_negotiation"] = code == 200 and "markdown" in ctype
    if not any(v for k, v in snap.items() if k != "checked") and code is None:
        snap = {"checked": False, "note": "network blocked in this environment"}
    return snap
