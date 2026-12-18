"""Turns a scored lead into a channel plan + personalised opener. Deterministic templates
(no LLM cost); an LLM pass can rewrite the opener later but never invents the signal."""

OPENERS = {
    "agent_interface_shipped": "Saw {repo_short} just {verb} \"{title}\" ({date}). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?",
    "agent_docs_work": "Your {date} PR \"{title}\" is rewriting docs for coding agents. We run Claude Code, Codex, Cursor and Gemini CLI against docs like yours and show which tasks pass and where they break.",
    "agent_failure_reported": "Noticed the issue \"{title}\" on {repo_short} ({date}): an agent getting your API wrong in public. We can replay that exact task across 4 agents x N runs and tell you which doc/SDK fix makes it pass.",
    "mcp_in_production_issues": "Your MCP server is getting real-world bug reports (\"{title}\", {date}). We host and monitor MCP servers (Kiwi.com, Bitmovin, TwelveLabs) and run regression evals on every change.",
}

SEQUENCE = [
    {"day": 0, "channel": "GitHub-native touch", "action": "Star/react; if useful, leave a genuinely helpful comment on the PR/issue (no pitch). Builds recognition with a technical buyer."},
    {"day": 1, "channel": "LinkedIn", "action": "Connection request, no note (higher accept rate with engineers). Follow their company page."},
    {"day": 2, "channel": "Email #1", "action": "Signal-based opener + free Agent Readiness report attached (Alpic scanner run on their domain + 1 agent test on the exact task from the signal)."},
    {"day": 4, "channel": "LinkedIn DM", "action": "If connected: 2 lines + screenshot of the failing agent run. Ask: 'want the full trace?'"},
    {"day": 7, "channel": "Email #2", "action": "Proof: Mintlify data (agents = majority of docs traffic) + a peer case (Together AI's docs-MCP eval jumped from 67% to 96%) + offer a 20-min teardown."},
    {"day": 10, "channel": "X reply / quote", "action": "If they post publicly about agents/docs: thoughtful reply with a data point. Social proof before the last ask."},
    {"day": 14, "channel": "Email #3 (breakup)", "action": "Offer to run 25 tasks on their product for free in Alpic early access; otherwise close the loop."},
]


def opener(lead):
    s = lead["top_signal"]
    verb = "merged" if s.get("merged") else "opened"
    return OPENERS[s["signal_id"]].format(repo_short=s["repo"], verb=verb, title=s["title"][:90], date=s["date"])


def channel_plan(person):
    primary = "Email + LinkedIn" if person.get("linkedin") else "Email (GitHub commit email / domain pattern) + X" if person.get("x_handle") else "Email + LinkedIn search"
    return primary
