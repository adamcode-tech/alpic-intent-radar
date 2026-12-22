# Alpic intent radar, 2026-12-22

## 1. Jannik Maierhöfer - Engineer (inferred from repo activity) @ Langfuse (score 375.8)
- Signal: [docs(gateway): describe the AI Gateway beyond OpenAI and Anthropic in llms.txt and the self-hosting guide](https://github.com/langfuse/langfuse-docs/pull/4935) - 2026-12-21 (agent_interface_shipped)
- Also: [docs(gateway): place regional host comments inline in MCP Gateway JSON snippets](https://github.com/langfuse/langfuse-docs/pull/4964) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(gateway): align MCP, rate limits, and group availability](https://github.com/langfuse/langfuse-docs/pull/4952) - 2026-12-21 (agent_interface_shipped)
- Also: [docs: mention the AI Gateway in the README](https://github.com/langfuse/langfuse-js/pull/1165) - 2026-12-22 (agent_docs_work)
- Also: [docs(handbook): update Pydantic AI token double-counting guidance](https://github.com/langfuse/langfuse-docs/pull/4967) - 2026-12-22 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 11 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langfuse/langfuse-docs just merged "docs(gateway): describe the AI Gateway beyond OpenAI and Anthropic in llms.txt and the sel" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 2. Abhi Aiyer - Founder / exec @ Mastra (score 357.8)
- Signal: [fix(core): keep channel webhook routes for agents exposed by MCP servers](https://github.com/mastra-ai/mastra/pull/34164) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(playground-ui): add stories for the AI chat UI](https://github.com/mastra-ai/mastra/pull/34240) - 2026-12-22 (agent_docs_work)
- Also: [fix(core,mcp): trim trailing slashes in linear time](https://github.com/mastra-ai/mastra/pull/34118) - 2026-12-21 (agent_interface_shipped)
- Also: [fix(mcp): share one reconnect between parallel calls after a server exits](https://github.com/mastra-ai/mastra/pull/34180) - 2026-12-22 (agent_interface_shipped)
- Also: [[BUG] `mastra scorers add` writes `model: openai('gpt-4o-mini')`, which OpenAI shuts down on 14 January 2027](https://github.com/mastra-ai/mastra/issues/34153) - 2026-12-22 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 10 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw mastra-ai/mastra just merged "fix(core): keep channel webhook routes for agents exposed by MCP servers" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 3. Andre Landgraf - Developer advocate / engineer, MCP server owner (to verify) @ neondatabase (score 229.3)
- Signal: [docs: neon mcp --category accepts every MCP category](https://github.com/neondatabase/website/pull/7667) - 2026-12-21 (agent_interface_shipped)
- Also: [docs: add AI Gateway guides for 14 more coding agents and chat apps](https://github.com/neondatabase/website/pull/7684) - 2026-12-22 (agent_docs_work)
- Also: [chore: sync agent skills from upstream (3.1.6)](https://github.com/neondatabase/website/pull/7670) - 2026-12-21 (agent_interface_shipped)
- Also: [fix(cli): accept every MCP category mcp.neon.tech serves](https://github.com/neondatabase/neon-pkgs/pull/1575) - 2026-12-21 (agent_interface_shipped)
- Also: [AI Gateway: GPT models on chat completions reject OpenAI custom tools with `Missing 'function' in the tool specification`](https://github.com/neondatabase/website/issues/7634) - 2026-12-21 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 10 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw neondatabase/website just merged "docs: neon mcp --category accepts every MCP category" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 4. Svetoslav Dekov - Engineer (inferred from repo activity) @ n8n - Workflow Automation (score 208.1)
- Signal: [feat(core, editor): Add interactive apps to custom MCP servers](https://github.com/n8n-io/n8n/pull/48314) - 2026-12-21 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (agent_failure_reported)
- Also: [Microsoft Teams Agent integration fails because threadId exceeds PostgreSQL VARCHAR(255) limit](https://github.com/n8n-io/n8n/issues/48176) - 2026-12-18 (agent_failure_reported)
- Also: [refactor(core): Move MCP post-save metrics into the MCP module](https://github.com/n8n-io/n8n/pull/48369) - 2026-12-21 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw n8n-io/n8n just opened "feat(core, editor): Add interactive apps to custom MCP servers" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 5. Jiayi-Ye02 - Engineer (inferred from repo activity) @ Agora.io (score 197.0)
- Signal: [feat: include English and Chinese page descriptions in Markdown and llms.txt section indexes](https://github.com/AgoraIO/docs-portal/pull/1734) - 2026-12-17 (agent_interface_shipped)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-ts/pull/156) - 2026-12-22 (agent_docs_work)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-python/pull/147) - 2026-12-22 (agent_docs_work)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-go/pull/152) - 2026-12-22 (agent_docs_work)
- Also: [[Docs]: Add Fish Audio Realtime-1 Mini and Gemini ASR models for Agents SDK v2.17](https://github.com/AgoraIO/docs-portal/issues/1675) - 2026-12-15 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw AgoraIO/docs-portal just merged "feat: include English and Chinese page descriptions in Markdown and llms.txt section index" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 6. David Cramer - Engineer (inferred from repo activity) @ Sentry (score 172.4)
- Signal: [feat(mcp-gateway): Give other agents Junior's tools, accounts, and skills](https://github.com/getsentry/junior/pull/5985) - 2026-12-21 (agent_interface_shipped)
- Also: [AI Agents cost: Anthropic 1-hour cache writes priced at the 5-minute rate](https://github.com/getsentry/sentry/issues/135693) - 2026-12-21 (agent_failure_reported)
- Also: [test(cloudflare): Move the cloudflare-mcp E2E app to an integration test](https://github.com/getsentry/sentry-javascript/pull/27745) - 2026-12-22 (agent_interface_shipped)
- Also: [Vercel AI: execute_tool spans stay "ok" when an MCP tool returns isError: true (while Sentry's own mcp.server span says error)](https://github.com/getsentry/sentry-javascript/issues/27580) - 2026-12-17 (mcp_in_production_issues)
- Also: [Hosted MCP: 30-day OAuth expiration breaks unattended automations and Claude Code routines](https://github.com/getsentry/toolkit/issues/3439) - 2026-12-22 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw getsentry/junior just merged "feat(mcp-gateway): Give other agents Junior's tools, accounts, and skills" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 7. Rakshith Ramprakash - Engineer (inferred from repo activity) @ Firecrawl (score 163.7)
- Signal: [feat: remove firecrawl_agent tools from MCP](https://github.com/firecrawl/firecrawl-mcp-server/pull/887) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(mcp): add official Perplexity connector to MCP and Alexandria pages](https://github.com/firecrawl/firecrawl-docs/pull/1957) - 2026-12-22 (agent_interface_shipped)
- Also: [feat(mcp): add opt-in creator card to firecrawl_search results](https://github.com/firecrawl/firecrawl-mcp-server/pull/886) - 2026-12-21 (agent_interface_shipped)
- Also: [docs(mcp): lead Get Started with Claude Code setup and add an FAQ](https://github.com/firecrawl/firecrawl-docs/pull/1920) - 2026-12-16 (agent_docs_work)
- Also: [Submitting ClickHouse Loom (self-hosted MCP context plane) to DevDex Eval](https://github.com/firecrawl/benchmark-devdex/issues/24) - 2026-12-19 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw firecrawl/firecrawl-mcp-server just merged "feat: remove firecrawl_agent tools from MCP" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 8. Martin Buhr - Founder & CEO (to verify) @ Tyk Technologies (score 160.2)
- Signal: [feat(mcp): MCP servers say who governs access to them (TAS-125, znqr.46)](https://github.com/TykTechnologies/ai-studio/pull/1708) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(identity): an agent's minimum assurance has the edition and Microgateway checks (TAS-123)](https://github.com/TykTechnologies/ai-studio/pull/1727) - 2026-12-22 (agent_docs_work)
- Also: [docs(identity): agent identity overview, spec and changelog (TAS-84, znqr.50)](https://github.com/TykTechnologies/ai-studio/pull/1713) - 2026-12-22 (agent_docs_work)
- Also: [docs(identity): agent screens, chat-only project tools, user tokens on Microgateways (TAS-84)](https://github.com/TykTechnologies/ai-studio/pull/1738) - 2026-12-22 (agent_docs_work)
- Also: [MCP proxy with OR authentication drops the WWW-Authenticate resource_metadata header on 401](https://github.com/TykTechnologies/tyk/issues/9079) - 2026-12-13 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw TykTechnologies/ai-studio just merged "feat(mcp): MCP servers say who governs access to them (TAS-125, znqr.46)" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 9. Igor Lukanin - Developer Relations lead (to verify) @ Cube (score 149.6)
- Signal: [docs: GitHub in the MCP connector directory](https://github.com/cube-js/cube/pull/14321) - 2026-12-22 (agent_interface_shipped)
- Also: [docs: Move dialog, workspace search and MCP interactive view screenshots](https://github.com/cube-js/cube/pull/14212) - 2026-12-19 (agent_interface_shipped)
- Also: [docs: MCP connector tool titles, badges and search](https://github.com/cube-js/cube/pull/14141) - 2026-12-19 (agent_interface_shipped)
- Also: [docs: agent query timeout on MCP result pages, chart CSV and Load all results](https://github.com/cube-js/cube/pull/14303) - 2026-12-21 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 4 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw cube-js/cube just merged "docs: GitHub in the MCP connector directory" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 10. Mason Daugherty - Engineer @ LangChain (score 144.5)
- Signal: [fix(code): review resolved MCP tool calls in Auto mode](https://github.com/langchain-ai/deepagents/pull/8758) - 2026-12-21 (agent_interface_shipped)
- Also: [fix(code): keep conversation state out of the MCP tool middleware's trace span](https://github.com/langchain-ai/deepagents/pull/8666) - 2026-12-21 (agent_interface_shipped)
- Also: [test(code): give the MCP startup deadline tests time to reach the server](https://github.com/langchain-ai/deepagents/pull/8736) - 2026-12-21 (agent_interface_shipped)
- Also: [[deepagents]: Browser use: worked example of Playwright MCP on a remote CDP browser](https://github.com/langchain-ai/docs/issues/8836) - 2026-12-15 (mcp_in_production_issues)
- Also: [Incompatibility in dependencies between mcp >= 2.3 and pydantic <=2.10](https://github.com/langchain-ai/langchain/issues/42488) - 2026-12-15 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langchain-ai/deepagents just merged "fix(code): review resolved MCP tool calls in Auto mode" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 11. João Moura - Founder / exec @ crewAI (score 122.4)
- Signal: [feat(mcp): replace the mcp sdk with crewai's own client](https://github.com/crewAIInc/crewAI/pull/11059) - 2026-12-20 (agent_interface_shipped)
- Also: [[BUG] A2AServerConfig.auth is documented as defaulting to SimpleTokenAuth, but no auth is applied](https://github.com/crewAIInc/crewAI/issues/11226) - 2026-12-22 (agent_failure_reported)
- Also: [[BUG] OpenAI structured streaming silently drops tool calls in both synchronous and asynchronous completions](https://github.com/crewAIInc/crewAI/issues/10920) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] Non-streaming OpenAI Responses calls silently return empty text and update conversation state when status is failed](https://github.com/crewAIInc/crewAI/issues/10907) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] MCP tool calls fail when an argument has format date-time, date, uri or uuid](https://github.com/crewAIInc/crewAI/issues/11102) - 2026-12-20 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw crewAIInc/crewAI just merged "feat(mcp): replace the mcp sdk with crewai's own client" (2026-12-20). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 12. Ali Tarık Şahin - Developer Experience @ Upstash (score 105.3)
- Signal: [MCP Box 0.3.0 — Update servers from the project folder, manage settings from the CLI and share tool docs](https://github.com/upstash/mcp-box/pull/8) - 2026-12-22 (agent_interface_shipped)
- Also: [CTX7-4822: Give MCP task clients a first code index sooner](https://github.com/upstash/context7/pull/4325) - 2026-12-22 (agent_interface_shipped)
- Also: [Deploy local MCP servers with a guided CLI, dashboard and tool docs](https://github.com/upstash/mcp-box/pull/6) - 2026-12-21 (agent_interface_shipped)
- Also: [[Bug] Remote MCP tools/list response stalls at ~16 KB when experimental tools are enabled](https://github.com/upstash/context7/issues/4294) - 2026-12-20 (mcp_in_production_issues)
- Also: [Context7 MCP v4.9.15 is listed on mcpget, install verified](https://github.com/upstash/context7/issues/4271) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw upstash/mcp-box just merged "MCP Box 0.3.0 — Update servers from the project folder, manage settings from the CLI and s" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 13. Rafael Audibert - Product @ PostHog (score 98.8)
- Signal: [docs(mcp): add Cloudflare and Okta hints for enterprise auth](https://github.com/PostHog/posthog.com/pull/23931) - 2026-12-21 (agent_interface_shipped)
- Also: [Add Fidaryn Code to the supported code editors on the MCP docs page](https://github.com/PostHog/posthog/issues/150472) - 2026-12-17 (mcp_in_production_issues)
- Also: [Merge gate: deny when the hook throws, so a crash fails closed](https://github.com/PostHog/hedge/issues/788) - 2026-12-14 (agent_failure_reported)
- Also: [PostHog MCP not available in local sessions: `"placement": "server"` in `mcp.json`](https://github.com/PostHog/ai-plugin/issues/353) - 2026-12-21 (mcp_in_production_issues)
- Also: [Feature request: mcp analytics - link to a single session](https://github.com/PostHog/posthog/issues/150485) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw PostHog/posthog.com just merged "docs(mcp): add Cloudflare and Okta hints for enterprise auth" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 14. Alex Soffronow Pagonidis - Engineer (inferred from repo activity) @ ClickHouse (score 97.1)
- Signal: [Onboarding: suggest MCP servers that fit the work](https://github.com/ClickHouse/nerve/pull/932) - 2026-12-22 (agent_interface_shipped)
- Also: [The MCP reference states the tools/list schema size](https://github.com/ClickHouse/loom/pull/5865) - 2026-12-22 (agent_interface_shipped)
- Also: [Continue an Antigravity turn when an MCP server does not load](https://github.com/ClickHouse/nerve/pull/933) - 2026-12-22 (agent_interface_shipped)
- Also: [Expose Postgres JWT providers and MCP access in the CLI (#1635)](https://github.com/ClickHouse/clickhousectl/issues/1639) - 2026-12-21 (mcp_in_production_issues)
- Also: [Serve an MCP Server Card at /mcp/server-card for pre-connection discovery](https://github.com/ClickHouse/loom/issues/4368) - 2026-12-16 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw ClickHouse/nerve just merged "Onboarding: suggest MCP servers that fit the work" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 15. Heston Hoffman - Engineer (inferred from repo activity) @ Datadog, Inc. (score 93.8)
- Signal: [[DOCS-16702] Update Access Control for MCP](https://github.com/DataDog/documentation/pull/43147) - 2026-12-17 (agent_interface_shipped)
- Also: [Add get_change_stories to MCP Server core tools](https://github.com/DataDog/documentation/pull/43276) - 2026-12-21 (agent_interface_shipped)
- Also: [Give AI agents the MCP Server endpoint near the top of the MCP pages](https://github.com/DataDog/documentation/pull/43214) - 2026-12-18 (agent_interface_shipped)
- Also: [Request: add pyxcp 0.31.1/0.31.2 and zotero-mcp-server 0.18.1 (compromised releases, Dec 2026)](https://github.com/DataDog/malicious-software-packages-dataset/issues/777) - 2026-12-15 (mcp_in_production_issues)
- Also: [Traces(otlp): reconsider the deprecated apm_config.disable_rare_sampler](https://github.com/DataDog/saluki/issues/3630) - 2026-12-02 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw DataDog/documentation just merged "[DOCS-16702] Update Access Control for MCP" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

