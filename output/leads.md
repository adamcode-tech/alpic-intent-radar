# Alpic intent radar, 2026-12-18

## 1. Svetoslav Dekov - Engineer (inferred from repo activity) @ n8n-io (score 268.5)
- Signal: [fix(core): Suggest refreshing the MCP tool list when a tool is missing](https://github.com/n8n-io/n8n/pull/48149) - 2026-12-18 (agent_interface_shipped)
- Also: [docs: Explain how to refresh stale MCP tools in ChatGPT (N8N-12362)](https://github.com/n8n-io/n8n-docs/pull/5998) - 2026-12-18 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (agent_failure_reported)
- Also: [docs: document the get_dependencies MCP tool](https://github.com/n8n-io/n8n-docs/pull/5980) - 2026-12-17 (agent_interface_shipped)
- Also: [Microsoft Teams Agent integration fails because threadId exceeds PostgreSQL VARCHAR(255) limit](https://github.com/n8n-io/n8n/issues/48176) - 2026-12-18 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw n8n-io/n8n just merged "fix(core): Suggest refreshing the MCP tool list when a tool is missing" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 2. Mohammad Lareb Zafar - Engineer (inferred from repo activity) @ ClickHouse (score 175.4)
- Signal: [Over MCP, a namespace.list_mine row where the token holds no role says token_role none](https://github.com/ClickHouse/loom/pull/5033) - 2026-12-18 (agent_interface_shipped)
- Also: [An MCP call whose other key names an org has no org filled, and the screen and the cell pre-check read the same](https://github.com/ClickHouse/loom/pull/4997) - 2026-12-18 (agent_interface_shipped)
- Also: [The MCP Registry listing calls ClickHouse Loom the context plane for coding agents](https://github.com/ClickHouse/loom/pull/4945) - 2026-12-18 (agent_interface_shipped)
- Also: [A set but unusable LOOM_HOOK_EXIT_MS hides LOOM_HOOK_TIMEOUT_MS in foreground hooks](https://github.com/ClickHouse/loom/issues/4791) - 2026-12-17 (agent_failure_reported)
- Also: [`saveWindow` starts the brief hand-off past its deadline when its timer fires early](https://github.com/ClickHouse/loom/issues/4807) - 2026-12-17 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw ClickHouse/loom just merged "Over MCP, a namespace.list_mine row where the token holds no role says token_role none" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 3. Simon Hellmayr - Engineer (inferred from repo activity) @ getsentry (score 174.8)
- Signal: [docs(python): Add SDK 2.x note to the MCP product page examples](https://github.com/getsentry/sentry-docs/pull/21334) - 2026-12-18 (agent_interface_shipped)
- Also: [feat(mcp-gateway): Give other agents Junior's tools, accounts, and skills](https://github.com/getsentry/junior/pull/5898) - 2026-12-18 (agent_interface_shipped)
- Also: [fix(server-utils): Mark Vercel AI tool spans as failed on MCP errors](https://github.com/getsentry/sentry-javascript/pull/27583) - 2026-12-17 (agent_interface_shipped)
- Also: [Vercel AI: execute_tool spans stay "ok" when an MCP tool returns isError: true (while Sentry's own mcp.server span says error)](https://github.com/getsentry/sentry-javascript/issues/27580) - 2026-12-17 (mcp_in_production_issues)
- Also: [Bundled Pi model catalog outdated](https://github.com/getsentry/warden/issues/661) - 2026-12-15 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw getsentry/sentry-docs just opened "docs(python): Add SDK 2.x note to the MCP product page examples" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 4. Rishi Raj Jain - Engineer (inferred from repo activity) @ neondatabase (score 174.0)
- Signal: [docs: add a backups FAQ and a SQLite migration guide for the Neon MCP Server](https://github.com/neondatabase/website/pull/7607) - 2026-12-18 (agent_interface_shipped)
- Also: [chore: sync agent skills from upstream](https://github.com/neondatabase/website/pull/7595) - 2026-12-17 (agent_interface_shipped)
- Also: [docs: remove last-used claims from coding agent AI Gateway guides](https://github.com/neondatabase/website/pull/7611) - 2026-12-18 (agent_docs_work)
- Also: [docs: add coding agent use case to AI Gateway overview](https://github.com/neondatabase/website/pull/7610) - 2026-12-18 (agent_docs_work)
- Also: [docs: document AI Gateway model restrictions by billing country](https://github.com/neondatabase/website/pull/7583) - 2026-12-17 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped).
- Opener: Saw neondatabase/website just merged "docs: add a backups FAQ and a SQLite migration guide for the Neon MCP Server" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 5. Jiayi-Ye02 - Engineer (inferred from repo activity) @ AgoraIO (score 164.6)
- Signal: [feat: include English and Chinese page descriptions in Markdown and llms.txt section indexes](https://github.com/AgoraIO/docs-portal/pull/1734) - 2026-12-17 (agent_interface_shipped)
- Also: [[Docs]: Add Fish Audio Realtime-1 Mini and Gemini ASR models for Agents SDK v2.17](https://github.com/AgoraIO/docs-portal/issues/1675) - 2026-12-15 (agent_failure_reported)
- Also: [docs: add a voice agent to Next.js with Claude Code, Cursor, or Codex](https://github.com/AgoraIO/docs-portal/pull/1733) - 2026-12-17 (agent_docs_work)
- Also: [[P2] V3: Assess direct MCP tools for V3 Platform operations](https://github.com/AgoraIO/cli/issues/108) - 2026-12-18 (mcp_in_production_issues)
- Also: [[Docs]: Review English Analytics MCP setup and verification fixes (#1630)](https://github.com/AgoraIO/docs-portal/issues/1632) - 2026-12-09 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw AgoraIO/docs-portal just merged "feat: include English and Chinese page descriptions in Markdown and llms.txt section index" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 6. hiba-firecrawl - Engineer (inferred from repo activity) @ firecrawl (score 161.8)
- Signal: [docs(mcp): lead Get Started with Claude Code setup and add an FAQ](https://github.com/firecrawl/firecrawl-docs/pull/1920) - 2026-12-16 (agent_interface_shipped)
- Also: [docs(mcp): document shopping_search tool and condition filter](https://github.com/firecrawl/firecrawl-docs/pull/1896) - 2026-12-14 (agent_interface_shipped)
- Also: [Revert "feat(alexandria): surface Creator Vault attribution and usage controls in MCP (#820)"](https://github.com/firecrawl/firecrawl-mcp-server/pull/825) - 2026-12-12 (agent_interface_shipped)
- Also: [docs(mcp): lead Get Started with Claude Code setup and add an FAQ](https://github.com/firecrawl/firecrawl-docs/pull/1920) - 2026-12-16 (agent_docs_work)
- Also: [firecrawl-local `mcp`: headless Chrome and its profile are left running when the MCP process is terminated](https://github.com/firecrawl/firecrawl/issues/6390) - 2026-12-15 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw firecrawl/firecrawl-docs just opened "docs(mcp): lead Get Started with Claude Code setup and add an FAQ" (2026-12-16). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 7. Weiko - Engineer (inferred from repo activity) @ twentyhq (score 154.9)
- Signal: [docs(agent-skills): run Twenty CLI browser login in an interactive terminal](https://github.com/twentyhq/twenty/pull/33601) - 2026-12-16 (agent_interface_shipped)
- Also: [docs(agent-skills): use the app quality checklist before handoff](https://github.com/twentyhq/twenty/pull/33599) - 2026-12-16 (agent_interface_shipped)
- Also: [Return an optional preview link for front components built through MCP](https://github.com/twentyhq/twenty/pull/33477) - 2026-12-15 (agent_interface_shipped)
- Also: [MCP tools: remaining coverage, fixes and decisions](https://github.com/twentyhq/core-team-issues/issues/3306) - 2026-12-17 (mcp_in_production_issues)
- Also: [Update outdated React 18 version in root CLAUDE.md and clarify consumer scope of packages/twenty-agent-skills/AGENTS.md](https://github.com/twentyhq/twenty/issues/32541) - 2026-12-07 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw twentyhq/twenty just merged "docs(agent-skills): run Twenty CLI browser login in an interactive terminal" (2026-12-16). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 8. Adam Chmara - Engineer (inferred from repo activity) @ novuhq (score 143.3)
- Signal: [chore(root): shared agent skills for writing PRs and recording proof videos fixes NV-9939](https://github.com/novuhq/novu/pull/13803) - 2026-12-16 (agent_interface_shipped)
- Also: [refactor(api-service): read MCP workflow runs from /v1/notifications fixes NV-9921](https://github.com/novuhq/novu/pull/13763) - 2026-12-15 (agent_interface_shipped)
- Also: [fix(dashboard): agent What's next Connect guides sign users in with subscriber tokens fixes NV-9933](https://github.com/novuhq/novu/pull/13792) - 2026-12-16 (agent_docs_work)
- Also: [fix(mcp-server): serve a favicon so the Claude directory shows the Novu icon](https://github.com/novuhq/novu/pull/13674) - 2026-12-08 (agent_interface_shipped)
- Also: [🐛 Bug Report: managed agent generation hard-codes `gpt-5-mini`, which OpenAI shuts down on December 11, 2026](https://github.com/novuhq/novu/issues/13638) - 2026-12-07 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped).
- Opener: Saw novuhq/novu just merged "chore(root): shared agent skills for writing PRs and recording proof videos fixes NV-9939" (2026-12-16). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 9. Lukas Masuch - Engineer (inferred from repo activity) @ streamlit (score 138.6)
- Signal: [[docs] Reduce tokens the bundled agent skill loads per task](https://github.com/streamlit/streamlit/pull/18437) - 2026-12-18 (agent_interface_shipped)
- Also: [[docs] Reduce tokens the bundled agent skill loads per task](https://github.com/streamlit/streamlit/pull/18437) - 2026-12-18 (agent_docs_work)
- Also: [[feature] Draw maps in the MCP Apps view with raster tiles](https://github.com/streamlit/streamlit/pull/18443) - 2026-12-18 (agent_interface_shipped)
- Also: [[feature] Run the frontend as an MCP Apps view from the CDN](https://github.com/streamlit/streamlit/pull/18442) - 2026-12-18 (agent_interface_shipped)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 4 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw streamlit/streamlit just opened "[docs] Reduce tokens the bundled agent skill loads per task" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 10. Heston Hoffman - Engineer (inferred from repo activity) @ DataDog (score 127.8)
- Signal: [[DOCS-16702] Update Access Control for MCP](https://github.com/DataDog/documentation/pull/43147) - 2026-12-17 (agent_interface_shipped)
- Also: [fix(llmobs): require processors to opt in to MCP intent](https://github.com/DataDog/dd-trace-js/pull/11807) - 2026-12-16 (agent_interface_shipped)
- Also: [Add Datadog MCP server configuration](https://github.com/DataDog/dd-sdk-kotlin-multiplatform/pull/380) - 2026-12-17 (agent_interface_shipped)
- Also: [Request: add pyxcp 0.31.1/0.31.2 and zotero-mcp-server 0.18.1 (compromised releases, Dec 2026)](https://github.com/DataDog/malicious-software-packages-dataset/issues/777) - 2026-12-15 (mcp_in_production_issues)
- Also: [Traces(otlp): reconsider the deprecated apm_config.disable_rare_sampler](https://github.com/DataDog/saluki/issues/3630) - 2026-12-02 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw DataDog/documentation just merged "[DOCS-16702] Update Access Control for MCP" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 11. Fahreddin Özcan - Engineer (inferred from repo activity) @ upstash (score 122.6)
- Signal: [CTX7-4696: Expose optional enclosing declarations in MCP grep](https://github.com/upstash/context7/pull/4246) - 2026-12-17 (agent_interface_shipped)
- Also: [CTX7-4634: Expose impact sites and lexical search links in experimental MCP tools](https://github.com/upstash/context7/pull/4217) - 2026-12-16 (agent_interface_shipped)
- Also: [CTX7-4713: Remove the code navigation tools from the experimental MCP catalog](https://github.com/upstash/context7/pull/4262) - 2026-12-18 (agent_interface_shipped)
- Also: [Context7 MCP v4.9.15 is listed on mcpget, install verified](https://github.com/upstash/context7/issues/4271) - 2026-12-18 (mcp_in_production_issues)
- Also: [rules/context7-mcp.md still tells agents to use version-specific IDs](https://github.com/upstash/context7/issues/4257) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw upstash/context7 just merged "CTX7-4696: Expose optional enclosing declarations in MCP grep" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 12. Rafael Audibert - Engineer (inferred from repo activity) @ PostHog (score 111.0)
- Signal: [docs(mcp): align the ChatGPT managed authorization guide with OpenAI's help center](https://github.com/PostHog/posthog.com/pull/23792) - 2026-12-17 (agent_interface_shipped)
- Also: [Add Fidaryn Code to the supported code editors on the MCP docs page](https://github.com/PostHog/posthog/issues/150472) - 2026-12-17 (mcp_in_production_issues)
- Also: [Merge gate: deny when the hook throws, so a crash fails closed](https://github.com/PostHog/hedge/issues/788) - 2026-12-14 (agent_failure_reported)
- Also: [Feature request: mcp analytics - link to a single session](https://github.com/PostHog/posthog/issues/150485) - 2026-12-18 (mcp_in_production_issues)
- Also: [Feature request: mcp - "allow all" option for the PostHog connector in Claude](https://github.com/PostHog/posthog/issues/150374) - 2026-12-09 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw PostHog/posthog.com just merged "docs(mcp): align the ChatGPT managed authorization guide with OpenAI's help center" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 13. Ben Bachem - Engineer (inferred from repo activity) @ langfuse (score 100.1)
- Signal: [fix(halo): unwrap MCP results with metadata to restore report links](https://github.com/langfuse/langfuse/pull/22427) - 2026-12-17 (agent_interface_shipped)
- Also: [bug(sdk-js): LangfuseVercelAiSdkIntegration drops experimental_decide and experimental_extract telemetry](https://github.com/langfuse/langfuse/issues/21837) - 2026-12-09 (agent_failure_reported)
- Also: [MCP server: long tool names exceed 64 characters once clients prefix them](https://github.com/langfuse/langfuse/issues/21991) - 2026-12-12 (mcp_in_production_issues)
- Also: [bug: Halo fails on Azure AI Foundry project endpoints (input[N]: Invalid value: '') because type: "message" is missing](https://github.com/langfuse/langfuse/issues/21953) - 2026-12-11 (agent_failure_reported)
- Also: [In-App Agent — Unsigned `x-langfuse-in-app-agent-tool-override` Header Permits MCP Scope Escalation Upon Ephemeral Key Exposure](https://github.com/langfuse/langfuse/issues/22529) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langfuse/langfuse just merged "fix(halo): unwrap MCP results with metadata to restore report links" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 14. Long Tran - Engineer (inferred from repo activity) @ temporalio (score 93.8)
- Signal: [Samples to demonstrate usage of Nexus-MCP](https://github.com/temporalio/nexus-connector-mcp/pull/69) - 2026-12-16 (agent_interface_shipped)
- Also: [Use go.temporal.io/nexus-mcp as the Go module path](https://github.com/temporalio/nexus-connector-mcp/pull/63) - 2026-12-14 (agent_interface_shipped)
- Also: [[typescript/strands-agents] reuse per-run mcp connections with factory arguments](https://github.com/temporalio/ai-integrations/pull/805) - 2026-12-16 (agent_interface_shipped)
- Also: [[Bug] python/claude_agent_sdk: Claude Code's own exit is retried, and a failure that keeps coming back reconnects forever](https://github.com/temporalio/ai-integrations/issues/794) - 2026-12-13 (agent_failure_reported)
- Also: [[Feature Request] strands-agents (TypeScript): per-run MCP client factory argument, with one session per run](https://github.com/temporalio/ai-integrations/issues/800) - 2026-12-15 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw temporalio/nexus-connector-mcp just merged "Samples to demonstrate usage of Nexus-MCP" (2026-12-16). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 15. Abhi Aiyer - Engineer (inferred from repo activity) @ mastra-ai (score 88.0)
- Signal: [fix(mcp): disable MCP client AsyncLocalStorage stores on disconnect](https://github.com/mastra-ai/mastra/pull/33817) - 2026-12-17 (agent_interface_shipped)
- Also: [[DOCS] Add Elaichi to the MCP registries table](https://github.com/mastra-ai/mastra/issues/33634) - 2026-12-16 (mcp_in_production_issues)
- Also: [[BUG] cloudflare-ai-gateway: Gemini 3 thought signatures dropped between tool-call steps (bundled @ai-sdk/openai-compatible 2.0.x)](https://github.com/mastra-ai/mastra/issues/33891) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] Factory MCP route (`mastracode/factory/src/mcp/routes.ts`) omits `propagateRequestAbort`, so disconnected clients leave in-flight MCP tool calls running to completion](https://github.com/mastra-ai/mastra/issues/32968) - 2026-12-10 (mcp_in_production_issues)
- Also: [[@mastra/mcp] A tool obtained before `MCPClient.disconnect()` reconnects (and spawns a new stdio server) when it is called again; with `registerProcessHooks: false` nothing closes that connection](https://github.com/mastra-ai/mastra/issues/33454) - 2026-12-15 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw mastra-ai/mastra just opened "fix(mcp): disable MCP client AsyncLocalStorage stores on disconnect" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

