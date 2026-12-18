# Alpic Intent Radar

**Start here: `python3 run_all.py`** runs the whole workflow and writes `output/crm_import.csv`, the file that feeds the CRM (Attio CSV import, or one POST per row to a Clay table). `--fast` reuses cached API answers.

Finds the B2B SaaS and DevTool teams who are investing in **agent readiness this month**: they are shipping something meant for AI agents, but nothing in their repo shows they measure whether agents actually succeed with it. That gap is what Alpic sells (Agent Readiness: scanner, agent testing, MCP Cloud analytics, Build Studio).

## The thesis: the best intent signal lives in public repos, not in intent-data vendors

Bombora-style "topic surges" are too vague for a market this new ("MCP" barely exists as a topic). The strongest predictor that a company needs Alpic is **engineering time spent on agent-facing surfaces in the last 30 days**, because:

1. **It costs money**. A merged PR on an MCP server, `llms.txt`, an agent skill or WebMCP means the team has budget and an owner.
2. **It is dated and linked**. Every signal comes with a URL and a timestamp, so the "why now" can be checked.
3. **It names the champion**. The PR author is the person who will feel the testing and measuring pain first.
4. **It comes before the pain Alpic fixes**. Shipping comes first. Then the question becomes "does Claude Code / Cursor / ChatGPT actually manage to use it?", and nobody can answer that without evals.

Mintlify's data shows why this matters now: by October 2026, agents made up 78% of traffic on the docs Mintlify hosts.

## Signals (see `config/signals.json`)

| Signal | Where it is captured | Weight | Meaning for Alpic |
|---|---|---|---|
| `agent_interface_shipped` | PRs by org members whose title mentions MCP, llms.txt, agent skills, WebMCP, server card, .well-known | 10 | They built an agent surface → Agent testing + MCP Cloud |
| `agent_docs_work` | PRs rewriting docs/quickstarts for coding agents | 8 | Docs change without evals → Agent testing (regressions) |
| `agent_failure_reported` | Issues where users report that Claude / Cursor / Copilot / Codex fail with the product (hallucinated, outdated, wrong code) | 12 | A public, reproducible pain point → the exact demo |
| `mcp_in_production_issues` | Issues filed against their MCP server | 7 | MCP live with real users → analytics, monitoring, hosting |

Scoring: `weight × recency (e^-age/14) × engagement × merged bonus × producer/consumer factor`, keeping the best 3 signals per family per account (so big orgs that open hundreds of PRs don't dominate), then a breadth bonus (+35% per additional signal family).
The producer/consumer factor keeps teams that expose **their** product to agents and down-weights teams that merely consume MCP inside their own agent.

## Pipeline

```
config/icp_seed_orgs.json  (252 DevTool / B2B SaaS GitHub orgs; extend with Apollo/Crustdata company search)
        │
        ▼
radar/detect.py   GitHub Search API, 10 orgs per query, bisects on unknown orgs, regex filters, bot/footer removal
        ▼
radar/score.py    account scoring + producer/consumer factor
        ▼
run.py            picks the champion (internal author, or the maintainer who replied to the issue)
        ▼
radar/enrich.py   GitHub profile → role from bio → overrides from Apollo/Crustdata (title + LinkedIn)
                  + static readiness snapshot (llms.txt, MCP server card, agent skills, markdown negotiation)
        ▼
radar/outreach.py signal-based opener + 14-day multichannel sequence
        ▼
output/leads.csv | leads.json | leads.md   (+ leads_curated.md, the reviewed top 15)
```

## Run

```bash
export GITHUB_TOKEN=ghp_...        # recommended: 5,000 req/h and the /users + /orgs endpoints
python run.py --top 25             # ~2 min with a warm cache, ~8 min cold
python run.py --today 2026-12-14   # reproducible run
```

There are no dependencies (stdlib only). In production it runs as a daily cron (GitHub Actions or Railway). New accounts are pushed to the CRM (Attio / HubSpot) with the signal as the first activity, and an Apollo/Clay enrichment fills in the verified title, email and LinkedIn.

## Outreach (channel + sequence)

Buyer map: **champion** = the PR author or the maintainer who answered the issue (engineer, DevRel, docs). **Economic buyer** = Head of DX / DevRel, VP Eng Platform, or the CTO at a startup under 50 people.

| Day | Channel | Action |
|---|---|---|
| 0 | GitHub | React to the PR/issue. Leave a useful comment only if we have something real to add (no pitch). |
| 1 | LinkedIn | Connection request without a note. |
| 2 | Email 1 | Signal-based opener plus a **free agent-readiness report**: Alpic scanner on their domain + 1 agent test on the exact task from the signal (4 agents × 3 runs). |
| 4 | LinkedIn DM | 2 lines + a screenshot of the failing run: "want the full trace?" |
| 7 | Email 2 | Proof: Mintlify traffic data, Together AI's eval (docs MCP 67% → 96%), Alpic customers (Kiwi.com, Bitmovin, TwelveLabs). Offer a 20-minute teardown. |
| 10 | X | A reply that adds a useful data point to a post of theirs about agents/docs. |
| 14 | Email 3 | "Want 25 tasks run on your product in early access? Otherwise I'll close this." |

Rules: one signal = one message (no generic blasting). The report is produced before contact, so the first email already carries value. The CEO/founder signs off on accounts with a score above 150 (founder-led for the top accounts).

---

# Module 2: Skybridge lead radar (`run_skybridge.py`)

Alpic's hottest leads are already in its own open-source repo: people who use Skybridge, hit a problem and open an issue.
This module ranks them by pain, using public GitHub data only.

| Step | File | What it does |
|---|---|---|
| 1. Collect | `skybridge_radar/collect.py` | Every issue and PR on `alpic-ai/skybridge` from the last 120 days (GitHub Search API), minus the Alpic team (`author_association`) and bots. Plus public dependents (repos that use Skybridge). |
| 2. Score | `skybridge_radar/score.py` | Puts each signal in the first matching pain tier (`config.PAIN_TIERS`), adds recency and engagement bonuses, keeps each person's hottest signal. Excludes security reports, competitors and deleted accounts. |
| 3. Identity | `skybridge_radar/identity.py` | Public profile only (name, bio, company, website, X). Optional verified title and work email from Apollo/Clay via `data/enrichment.json`. **Never** uses commit emails: GitHub's Acceptable Use Policies forbid using GitHub data for unsolicited email. |
| 4. Report | `skybridge_radar/report.py` | `output/skybridge_leads.csv` and `.md`, hottest first, with the excluded signals and the reason. |

Pain tiers (hottest first): blocked on Alpic Cloud (100), open issue hitting production (95), cross-client breakage (85), open issue (75), recently resolved issue (60), external contributor PR (50), public dependent (40).

```bash
GITHUB_TOKEN=ghp_... python run_skybridge.py --top 10
```

## Final list: two signals, one ranked output (`final/build_final.py`)

Alpic's paying customers are **companies** exposing their product to agents (B2B SaaS, DevTools, consumer brands), not individual developers. So the final list is account-first:

| Signal | What it proves | Where it is captured |
|---|---|---|
| **A. Account ships or breaks an agent surface this month** (module 1) | The company has budget, an owner and a deadline on agent readiness | GitHub PRs/issues of 252 B2B SaaS/DevTool orgs (MCP, llms.txt, agent skills, WebMCP, agent failures) |
| **B. Champion blocked on Skybridge** (module 2) | Someone inside already knows and uses Alpic's stack | Issues/PRs on `alpic-ai/skybridge`, kept only when the person's company is B2B SaaS/DevTool |

Each lead pairs a **champion** (the person closest to the signal) with a **buyer** (decision maker from Lusha's buying-group search). Contacts are Lusha work emails; people Lusha restricts for compliance get LinkedIn only. Non-ICP Skybridge users stay in `output/skybridge_leads.csv` as self-serve (Pro) and partner leads.

```
python3 run.py              # signal A
python3 run_skybridge.py    # signal B
python3 final/build_final.py  -> output/final_leads.csv / .md
```

## Module 3: signal D, sites being tested on Alpic's scanner (`run_scanner.py`)

Someone who scans their own site on scan.alpic.ai, fixes something, then scans again is the hottest inbound signal Alpic has. It covers every sector, including the travel and retail brands that make up most of Alpic's customers.

**Where it is captured**
- Outside Alpic: the public leaderboard API (`/api/leaderboard?sector=…`) lists, per sector, the domains people scan, with their scan count, last scan date, grade and report. On 2026-12-17 it covered 27k scans across 14k domains. Most listed domains sit at exactly 4 scans, which are the automatic re-scans, so only scans **above that baseline** count as human interest.
- Inside Alpic: `scanner_radar/webhook.py` receives each scan event. It tells the site owner apart from an agency, a competitor or a curious visitor, using reverse IP or an optional "email me the fixes" field.

**Pipeline**

```
collect.py   leaderboard / webhook  ->  domain, scan count, grade, report link, date
score.py     scans above baseline x recency x grade x sector fit; excludes customers, competitors, giants
site.py      reads the scanned site: brand, legal entity, people named in the legal notice
             (French law requires the publication director), JSON-LD founder, role mailboxes, LinkedIn, X
enrich.py    Lusha: the named person, then the account's decision maker; else the company mailbox
run_scanner.py -> output/scanner_leads.csv / .md
```

Rules: only data the company publishes itself, or B2B work emails from Lusha. Personal addresses are never guessed. Decision makers outside the buying centre (HR, ops) are dropped.

## Module 4: signal E, companies hiring to build agents or MCP servers (`run_jobs.py`)

A job ad is a budget decision made public. The classifier reads each ad and keeps the sentence that proves its verdict:

| Class | What the ad says | What Alpic does |
|---|---|---|
| producer | "remote MCP server so our service works inside ChatGPT, Claude, Copilot", "ChatGPT app", "agentic commerce" | Outbound to the CTO / Head of AI: Alpic builds, hosts and tests it |
| agent_product | a SaaS product team building agents into its own product, no MCP yet | Outbound to the product lead: exposing those agents to ChatGPT/Claude comes next |
| agency | an ESN or consultancy wiring MCP servers for its clients | Partnership: Alpic as their MCP platform |
| internal | MCP to connect internal tools or coding agents | Nurture only |

Source: Youno Cockpit or a lemlist signal agent in production (both watch job boards, LinkedIn included, under licence). The demo uses Indeed's official API. Contacts are searched by title (`TARGET_TITLES`), because generic "decision maker" searches returned HR and marketing heads.
