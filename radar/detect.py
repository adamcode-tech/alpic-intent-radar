"""Signal detection: turns GitHub activity in ICP orgs into dated, linked intent signals."""
import datetime as dt
import json
import re

INTERNAL = {"OWNER", "MEMBER", "COLLABORATOR"}


def validate_orgs(gh, logins):
    """Keep only logins that are real GitHub organizations; capture company metadata."""
    orgs = {}
    for login in logins:
        o = gh.org(login)
        if o is None and gh.org("github") is None:  # /orgs endpoint unavailable -> trust the seed list
            return {l.lower(): {"login": l, "company": l, "domain": "", "description": "", "twitter": None,
                                "public_repos": 0} for l in logins}
        if o and o.get("type", "Organization") == "Organization":
            orgs[o["login"].lower()] = {
                "login": o["login"],
                "company": o.get("name") or o["login"],
                "domain": (o.get("blog") or "").replace("https://", "").replace("http://", "").strip("/"),
                "description": o.get("description") or "",
                "twitter": o.get("twitter_username"),
                "public_repos": o.get("public_repos", 0),
            }
    return orgs


def _batches(items, n):
    for i in range(0, len(items), n):
        yield items[i:i + n]


def _search_chunk(gh, chunk, suffix):
    """One search for several orgs; if GitHub rejects the batch (unknown org -> 422), bisect."""
    res = gh.search_issues(" ".join(f"org:{l}" for l in chunk) + suffix)
    if res is not gh.EMPTY:
        return res.get("items", [])
    if len(chunk) == 1:
        return []
    mid = len(chunk) // 2
    return _search_chunk(gh, chunk[:mid], suffix) + _search_chunk(gh, chunk[mid:], suffix)


def detect(gh, orgs, cfg, today=None, batch=10, log=print):
    today = today or dt.date.today()
    since = (today - dt.timedelta(days=cfg["window_days"])).isoformat()
    bot = re.compile(cfg["bot_login_regex"])
    excl = re.compile(cfg["pain_regex_exclude"])
    footer = re.compile(cfg.get("footer_regex", "$^"))
    out = []
    logins = [o["login"] for o in orgs.values()]
    for sig in cfg["signals"]:
        must = re.compile(sig["must_match"], re.S)
        kind = "is:pr" if sig["type"] == "pr" else "is:issue"
        n_hits = 0
        for chunk in _batches(logins, batch):
            for it in _search_chunk(gh, chunk, f" {kind} created:>={since} {sig['query']}"):
                login = it["user"]["login"]
                body = re.sub(footer, "", it.get("body") or "")
                text = it["title"] if sig.get("match_on") == "title" else f"{it['title']}\n{body}"
                if bot.search(login) or excl.search(it["title"]) or not must.search(text):
                    continue
                assoc = it.get("author_association", "NONE")
                if sig["internal_only"] and assoc not in INTERNAL:
                    continue
                org_login = it["repository_url"].split("/repos/")[1].split("/")[0]
                out.append({
                    "signal_id": sig["id"],
                    "signal_label": sig["label"],
                    "weight": sig["weight"],
                    "why_now_template": sig["why_now"],
                    "org": org_login.lower(),
                    "repo": it["repository_url"].split("/repos/")[1],
                    "title": it["title"],
                    "url": it["html_url"],
                    "date": it["created_at"][:10],
                    "state": it["state"],
                    "merged": bool((it.get("pull_request") or {}).get("merged_at")),
                    "author": login,
                    "author_association": assoc,
                    "comments": it.get("comments", 0),
                    "reactions": (it.get("reactions") or {}).get("total_count", 0),
                    "comments_url": it["comments_url"],
                    "excerpt": re.sub(r"\s+", " ", (it.get("body") or ""))[:400],
                })
                n_hits += 1
        log(f"  {sig['id']}: {n_hits} signals")
    return out


def find_internal_responder(gh, signal, bot_regex):
    """For external issues, the person to contact is the org member who engaged with it."""
    bot = re.compile(bot_regex)
    for c in gh.issue_comments(signal["comments_url"]):
        if c.get("author_association") in INTERNAL and not bot.search(c["user"]["login"]):
            return c["user"]["login"]
    return None
