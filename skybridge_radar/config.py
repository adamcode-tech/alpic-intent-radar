"""Settings for the Skybridge lead radar. Everything tunable lives here."""

REPO = "alpic-ai/skybridge"

# Only look at recent activity: an issue from last year is not a "why now".
WINDOW_DAYS = 120

# GitHub `author_association` values that mean "works on the project" -> never a lead.
TEAM_ASSOCIATIONS = {"OWNER", "MEMBER", "COLLABORATOR"}
BOT_PATTERN = r"(?i)\[bot\]$|-bot$|dependabot|renovate|github-actions|copilot|cursor"

# ---------------------------------------------------------------------------
# Pain tiers, hottest first. A signal gets the score of the FIRST tier it matches.
# `kind`: "issue" or "pr". `state`: "open", "closed" or None (any).
# `pattern`: regex searched in title + body (None = any text); `match_on: "title"` = title only.
# ---------------------------------------------------------------------------
PAIN_TIERS = [
    {
        "id": "blocked_on_alpic_cloud",
        "label": "Blocked on Alpic Cloud, may leave",
        "kind": "issue", "state": "open",
        "pattern": r"(?i)alpic (cloud|gateway|platform|hosting|deploy)|hosted on alpic|deployed on alpic|\.alpic\.(ai|live)|host(ing)? (elsewhere|outside)",
        "score": 100,
        "why_now": "Their app runs on Alpic Cloud and is blocked by the platform right now. Fix it fast or they leave; then show them analytics and support they don't have today.",
    },
    {
        "id": "blocked_in_production",
        "label": "Open issue hitting a production app",
        "kind": "issue", "state": "open",
        "pattern": r"(?i)production|in prod\b|prod(uction)? (container|server|traffic)|\b\d{2,} tools\b|customers?|users? (report|see)",
        "score": 95,
        "why_now": "A real app in production is hurting today. This is the moment they need visibility (per-tool latency, errors by client) instead of measuring by hand.",
    },
    {
        "id": "cross_client_breakage",
        "label": "Works in one AI client, breaks in another",
        "kind": "issue", "state": None, "match_on": "title",
        "pattern": r"(?i)chatgpt|claude|cursor|codex|gemini|window\.openai|apps sdk|initiali[sz]ation limit",
        "score": 85,
        "why_now": "They just learned the hard way that each AI client behaves differently. Alpic's multi-agent testing catches this before users do.",
    },
    {
        "id": "open_issue",
        "label": "Open issue, still unresolved",
        "kind": "issue", "state": "open",
        "pattern": None,
        "score": 75,
        "why_now": "They are stuck on something right now and actively looking for a fix.",
    },
    {
        "id": "recently_resolved",
        "label": "Issue resolved recently",
        "kind": "issue", "state": "closed",
        "pattern": None,
        "score": 60,
        "why_now": "The team just helped them: the relationship is warm and the project is active.",
    },
    {
        "id": "external_contributor",
        "label": "External contributor (pull request)",
        "kind": "pr", "state": None,
        "pattern": None,
        "score": 50,
        "why_now": "They know Skybridge from the inside and build on it seriously.",
    },
]

# Bonuses / maluses added on top of the tier score.
RECENT_DAYS, RECENT_BONUS = 14, 15            # activity in the last 2 weeks
COMPANY_BONUS = 20                            # profile names a company or org
ENGAGEMENT_BONUS_PER_COMMENT, ENGAGEMENT_CAP = 3, 15
HOBBY_PATTERN = r"(?i)student|étudiant|hackathon|learning|side project|hobby"
HOBBY_MALUS = -40

# Dependents (repos that use Skybridge) are a cooler, usage-only signal.
DEPENDENT_SCORE = 40
DEPENDENT_WHY_NOW = "They ship a public app built on Skybridge: confirmed usage, no visible pain yet."
