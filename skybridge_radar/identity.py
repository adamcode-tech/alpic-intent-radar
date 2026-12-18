"""Step 3 - Identity: who is behind a GitHub login, using only what they chose to publish.

Allowed sources, in order:
  1. GitHub public profile: name, bio, company, website, X handle, location.
  2. The website / company the profile links to (role, contact page).
  3. A B2B data provider (Apollo, Clay) queried with name + company, for a WORK email
     and a verified title. This happens outside GitHub.

Never used: email addresses taken from commits, patches or the git log.
GitHub's Acceptable Use Policies (section 7) forbid using information from GitHub
to send unsolicited email, and those addresses are often personal (GDPR).
"""
import json
import os
import re
import urllib.request

ROLE_RULES = [
    (r"(?i)\b(founder|co-?founder|ceo|cto|owner|creator of)\b", "Founder / CEO / CTO"),
    (r"(?i)\b(vp|head|director|lead)\b", "Lead / head of team"),
    (r"(?i)devrel|developer advocate|developer relations", "Developer relations"),
    (r"(?i)product manager|\bpm\b", "Product"),
    (r"(?i)\b(ai|ml|llm)\b.{0,15}engineer", "AI engineer"),
    (r"(?i)full.?stack|front.?end|back.?end|software|engineer|developer|dev\b", "Software engineer"),
    (r"(?i)consult|freelance|agency", "Consultant / agency"),
    (r"(?i)student|étudiant", "Student"),
]


def infer_role(text):
    for pattern, role in ROLE_RULES:
        if text and re.search(pattern, text):
            return role
    return "Developer (inferred from GitHub activity)"


def _fetch_profile_api(login):
    """GitHub REST /users/{login}. Works with any normal token; returns None if blocked."""
    headers = {"User-Agent": "skybridge-lead-radar", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    try:
        with urllib.request.urlopen(urllib.request.Request(
                f"https://api.github.com/users/{login}", headers=headers), timeout=20) as r:
            u = json.load(r)
        return {k: u.get(k) for k in ("name", "bio", "company", "blog", "twitter_username", "location")}
    except Exception:
        return None


class ProfileStore:
    """Profiles are cached in data/profiles.json so a run is cheap and reproducible."""

    def __init__(self, path="data/profiles.json"):
        self.path = path
        self.cache = json.load(open(path)) if os.path.exists(path) else {}

    def get(self, login):
        if login not in self.cache:
            fetched = _fetch_profile_api(login)
            if fetched is not None:
                self.cache[login] = fetched
                json.dump(self.cache, open(self.path, "w"), indent=1, ensure_ascii=False)
        return self.cache.get(login) or {}


def resolve(login, store, enrichment=None):
    """Build the person card. `enrichment` = optional verified data from Apollo/Clay."""
    p = store.get(login)
    company = (p.get("company") or "").lstrip("@").strip()
    bio = p.get("bio") or ""
    person = {
        "github": f"https://github.com/{login}",
        "name": p.get("name") or login,
        "company": company or "(not on profile)",
        "role": infer_role(f"{bio} {company}"),
        "role_source": "GitHub bio (inferred)",
        "website": p.get("blog") or "",
        "x": f"https://x.com/{p['twitter_username']}" if p.get("twitter_username") else "",
        "linkedin": next((l for l in (p.get("blog") or "", bio) if "linkedin.com" in l), ""),
        "location": p.get("location") or "",
        "work_email": "",
        "contact": "",
        "contactable": bool(p.get("blog") or p.get("twitter_username")),
    }
    if enrichment and login in enrichment:
        person.update({k: v for k, v in enrichment[login].items() if v})
        person["role_source"] = f"public source: {enrichment[login].get('source', 'B2B provider')}"
        person["contactable"] = True
    return person
