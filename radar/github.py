"""Thin GitHub REST client (stdlib only) with rate-limit handling and on-disk cache."""
import hashlib
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
CACHE_DIR = os.environ.get("RADAR_CACHE", ".cache")


class GitHub:
    def __init__(self, token=None, cache=True):
        self.token = token or os.environ.get("GITHUB_TOKEN")
        self.cache = cache
        os.makedirs(CACHE_DIR, exist_ok=True)
        self._last_search = 0.0

    def _headers(self):
        h = {"Accept": "application/vnd.github+json", "User-Agent": "alpic-intent-radar",
             "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            h["Authorization"] = f"Bearer {self.token}"
        return h

    def get(self, path, params=None, search=False):
        url = path if path.startswith("http") else API + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        key = os.path.join(CACHE_DIR, hashlib.sha1(url.encode()).hexdigest() + ".json")
        if self.cache and os.path.exists(key) and time.time() - os.path.getmtime(key) < 6 * 3600:
            return json.load(open(key))
        if search:  # search API: 30 req/min authenticated -> keep >2.1s between calls
            wait = 2.2 - (time.time() - self._last_search)
            if wait > 0:
                time.sleep(wait)
            self._last_search = time.time()
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=self._headers()), timeout=30) as r:
                    data = json.load(r)
                if self.cache:
                    json.dump(data, open(key, "w"))
                return data
            except urllib.error.HTTPError as e:
                rate_limited = e.code == 429 or (e.code == 403 and e.headers.get("x-ratelimit-remaining") == "0")
                if e.code == 403 and not rate_limited:
                    return None  # endpoint not allowed for this token/session: degrade gracefully
                if rate_limited and attempt < 3:
                    reset = e.headers.get("x-ratelimit-reset")
                    time.sleep(min(60, max(5, int(reset) - time.time())) if reset else 20)
                    continue
                if e.code in (404, 422):
                    return None
                raise
        return None

    EMPTY = {"items": [], "total_count": -1}  # sentinel: query rejected (e.g. unknown org)

    def search_issues(self, q, per_page=100):
        return self.get("/search/issues", {"q": q, "per_page": per_page, "sort": "created", "order": "desc"},
                        search=True) or self.EMPTY

    def commit_name(self, login):
        """Fallback when /users is unavailable: the author name on their latest public commit."""
        r = self.get("/search/commits", {"q": f"author:{login}", "per_page": 1, "sort": "author-date"}, search=True)
        try:
            return r["items"][0]["commit"]["author"]["name"]
        except (TypeError, KeyError, IndexError):
            return None

    def org(self, login):
        return self.get(f"/orgs/{login}")

    def user(self, login):
        return self.get(f"/users/{login}")

    def issue_comments(self, comments_url):
        return self.get(comments_url, {"per_page": 30}) or []
