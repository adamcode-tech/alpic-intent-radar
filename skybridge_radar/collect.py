"""Step 1 - Collect: every issue and PR on the Skybridge repo, via the GitHub Search API.

The Search API returns, for each item, its author and `author_association`
(OWNER / MEMBER / CONTRIBUTOR / NONE...), so we can drop the Alpic team
without any extra call.
"""
import datetime as dt
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from . import config

API = "https://api.github.com"


def _get(url, retries=5):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "skybridge-lead-radar"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            # 403/429 = rate limit (primary or secondary): wait, then retry.
            if e.code not in (403, 429) or attempt == retries - 1:
                raise
            retry_after = e.headers.get("retry-after")
            reset = e.headers.get("x-ratelimit-reset")
            if retry_after:
                wait = int(retry_after)
            elif e.headers.get("x-ratelimit-remaining") == "0" and reset:
                wait = int(reset) - time.time()
            else:
                wait = 60 * (attempt + 1)
            wait = min(120, max(10, wait))
            print(f"      GitHub {e.code} rate limit, retry in {wait:.0f}s ({attempt + 1}/{retries - 1})")
            time.sleep(wait)


def search_items(kind, since):
    """All issues (kind='issue') or PRs (kind='pr') created since `since`, newest first."""
    query = f"repo:{config.REPO} is:{kind} created:>={since}"
    items, page = [], 1
    while True:
        url = f"{API}/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page, "sort": "created", "order": "desc"})
        batch = _get(url)["items"]
        items += batch
        if len(batch) < 100 or page == 10:   # Search API stops at 1,000 results
            return items
        page += 1
        time.sleep(2.2)                      # stay under 30 searches/minute


def is_external(item):
    """True if the author is neither on the Alpic team nor a bot."""
    login = item["user"]["login"]
    return (item.get("author_association") not in config.TEAM_ASSOCIATIONS
            and not re.search(config.BOT_PATTERN, login))


def to_signal(item, kind):
    """Keep only the fields the rest of the pipeline needs."""
    return {
        "kind": kind,
        "login": item["user"]["login"],
        "title": item["title"],
        "body": (item.get("body") or "")[:4000],
        "url": item["html_url"],
        "date": item["created_at"][:10],
        "state": item["state"],
        "comments": item.get("comments", 0),
    }


def collect(today=None, cache_path="data/skybridge_raw.json"):
    """Returns the external signals; caches the raw API answer for reproducible runs."""
    today = today or dt.date.today()
    since = (today - dt.timedelta(days=config.WINDOW_DAYS)).isoformat()
    if os.path.exists(cache_path):
        raw = json.load(open(cache_path))
    else:
        raw = {"issue": search_items("issue", since), "pr": search_items("pr", since)}
        json.dump(raw, open(cache_path, "w"), indent=1)
    return [to_signal(item, kind) for kind, items in raw.items() for item in items if is_external(item)]


def load_dependents(path="data/skybridge_dependents.json"):
    """Public repos listed under github.com/alpic-ai/skybridge/network/dependents.

    GitHub has no API for this page, so the list is exported once (by hand or with a
    browser) into a JSON file: [{"owner": "...", "repo": "...", "stars": 0}, ...]."""
    return json.load(open(path)) if os.path.exists(path) else []
