# Alpic intent radar, 2026-12-24

## 1. Abhi Aiyer - Founder / exec @ Mastra (score 198.3)
- Signal: [feat(mcp): let MCPServer turn off notification subscriptions](https://github.com/mastra-ai/mastra/pull/34431) - 2026-12-24 (agent_interface_shipped)
- Also: [fix(mcp): fall back to dynamic OAuth registration when metadata documents are unsupported](https://github.com/mastra-ai/mastra/pull/34390) - 2026-12-23 (agent_interface_shipped)
- Also: [Factory: repository skills fail to load when .claude/skills is a symlink to .agents/skills (SandboxFilesystem has no realpath)](https://github.com/mastra-ai/mastra/issues/34504) - 2026-12-24 (agent_failure_reported)
- Also: [[BUG] `mastra scorers add` writes `model: openai('gpt-4o-mini')`, which OpenAI shuts down on 14 January 2027](https://github.com/mastra-ai/mastra/issues/34153) - 2026-12-22 (agent_failure_reported)
- Also: [[BUG] Gemini 3/4: buildMessagesFromChunks drops/overwrites tool-call google.thoughtSignature when merging server:GOOGLE_SEARCH_WEB tool-result, causing HTTP 400 on step 2](https://github.com/mastra-ai/mastra/issues/34082) - 2026-12-21 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw mastra-ai/mastra just opened "feat(mcp): let MCPServer turn off notification subscriptions" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 2. Svetoslav Dekov - Engineer (inferred from repo activity) @ n8n - Workflow Automation (score 181.6)
- Signal: [feat(core): Collapse unsupported MCP workflow previews and test their impact](https://github.com/n8n-io/n8n/pull/48540) - 2026-12-22 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (agent_failure_reported)
- Also: [Data Table tool returns only 50 rows without telling the AI Agent, so its answers are wrong](https://github.com/n8n-io/n8n/issues/48568) - 2026-12-23 (agent_failure_reported)
- Also: [Microsoft Teams Agent integration fails because threadId exceeds PostgreSQL VARCHAR(255) limit](https://github.com/n8n-io/n8n/issues/48176) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw n8n-io/n8n just merged "feat(core): Collapse unsupported MCP workflow previews and test their impact" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 3. Daniel - Docs / Technical writing @ neondatabase (score 176.5)
- Signal: [chore: sync agent skills from upstream](https://github.com/neondatabase/website/pull/7779) - 2026-12-24 (agent_interface_shipped)
- Also: [docs: add AI Gateway guides for 7 more coding agents and chat apps](https://github.com/neondatabase/website/pull/7792) - 2026-12-24 (agent_docs_work)
- Also: [docs: add AI Gateway guides for 13 more coding agents and chat apps](https://github.com/neondatabase/website/pull/7723) - 2026-12-22 (agent_docs_work)
- Also: [AI Gateway: GPT models on chat completions reject OpenAI custom tools with `Missing 'function' in the tool specification`](https://github.com/neondatabase/website/issues/7634) - 2026-12-21 (agent_failure_reported)
- Also: [Neon MCP Server is listed on mcpget, endpoint verified](https://github.com/neondatabase/mcp-server-neon/issues/553) - 2026-12-19 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw neondatabase/website just merged "chore: sync agent skills from upstream" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 4. Jiayi-Ye02 - Engineer (inferred from repo activity) @ Agora.io (score 171.6)
- Signal: [docs: add a voice agent to an existing Next.js app with a coding agent](https://github.com/AgoraIO/docs-portal/pull/1779) - 2026-12-23 (agent_docs_work)
- Also: [feat: include English and Chinese page descriptions in Markdown and llms.txt section indexes](https://github.com/AgoraIO/docs-portal/pull/1734) - 2026-12-17 (agent_interface_shipped)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-ts/pull/156) - 2026-12-22 (agent_docs_work)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-python/pull/147) - 2026-12-22 (agent_docs_work)
- Also: [[Docs]: Add Fish Audio Realtime-1 Mini and Gemini ASR models for Agents SDK v2.17](https://github.com/AgoraIO/docs-portal/issues/1675) - 2026-12-15 (agent_failure_reported)
- Why now: Docs are being rewritten for agents. Without evals, every docs change is a guess. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Your 2026-12-23 PR "docs: add a voice agent to an existing Next.js app with a coding agent" is rewriting docs for coding agents. We run Claude Code, Codex, Cursor and Gemini CLI against docs like yours and show which tasks pass and where they break.
- Channel: Email + LinkedIn search

## 5. Mikyo King - Engineer (inferred from repo activity) @ Arize AI (score 166.2)
- Signal: [docs: Audit and update llms.txt](https://github.com/Arize-ai/phoenix/pull/19113) - 2026-12-23 (agent_interface_shipped)
- Also: [[BUG]: Eleven onboarding snippets on the project page pin `gpt-4o-mini`, which OpenAI shuts down on 14 January 2027](https://github.com/Arize-ai/phoenix/issues/19047) - 2026-12-22 (agent_failure_reported)
- Also: [[BUG]: MCP tool schemas omit the title field for agent sessions](https://github.com/Arize-ai/phoenix/issues/19010) - 2026-12-21 (mcp_in_production_issues)
- Also: [[js][claude-agent-sdk] OSS Scanner findings: 4 security findings and 4 bugs](https://github.com/Arize-ai/openinference/issues/4731) - 2026-12-15 (agent_failure_reported)
- Also: [Preview Phoenix MCP server changes in pull request artifacts](https://github.com/Arize-ai/phoenix/issues/19001) - 2026-12-20 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw Arize-ai/phoenix just merged "docs: Audit and update llms.txt" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 6. Mohammad Lareb Zafar - Engineer (inferred from repo activity) @ ClickHouse (score 161.2)
- Signal: [Include code-link staleness (`code_state`, `changed_since`) in `memory.list` entries](https://github.com/ClickHouse/loom/issues/6199) - 2026-12-23 (agent_failure_reported)
- Also: [Copied memory text is fenced on memory get, list, search and chain over MCP; chain sentences omit it](https://github.com/ClickHouse/loom/pull/6798) - 2026-12-24 (agent_interface_shipped)
- Also: [Strip empty string values from MCP tool schema enums to prevent Gemini API rejection](https://github.com/ClickHouse/loom/issues/6202) - 2026-12-23 (mcp_in_production_issues)
- Also: [Code navigation & MCP: per-file content_hash drift banners, fast-tier observer/fn-pointer edges, and non-error unindexed guidance](https://github.com/ClickHouse/loom/issues/5638) - 2026-12-21 (agent_failure_reported)
- Also: [The agent-framework migration guide names a surface for every step, and its worked example runs as a test](https://github.com/ClickHouse/loom/pull/6923) - 2026-12-24 (agent_docs_work)
- Why now: A real agent failure is now public on their repo. That is the exact problem Alpic's agent testing reproduces at scale. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Noticed the issue "Include code-link staleness (`code_state`, `changed_since`) in `memory.list` entries" on ClickHouse/loom (2026-12-23): an agent getting your API wrong in public. We can replay that exact task across 4 agents x N runs and tell you which doc/SDK fix makes it pass.
- Channel: Email (GitHub commit email / domain pattern) + X

## 7. hiba-firecrawl - Engineer (inferred from repo activity) @ Firecrawl (score 159.1)
- Signal: [docs(mcp): remove firecrawl_agent and firecrawl_agent_status from MCP docs](https://github.com/firecrawl/firecrawl-docs/pull/1962) - 2026-12-23 (agent_interface_shipped)
- Also: [docs(mcp): add official Perplexity connector to MCP and Alexandria pages](https://github.com/firecrawl/firecrawl-docs/pull/1957) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(mcp): lead with the server URL, product titles, tool arguments and troubleshooting](https://github.com/firecrawl/firecrawl-docs/pull/1965) - 2026-12-23 (agent_interface_shipped)
- Also: [docs: Cursor is now called Grok Build](https://github.com/firecrawl/firecrawl-docs/pull/1964) - 2026-12-23 (agent_docs_work)
- Also: [Hosted v2 MCP server (mcp.firecrawl.dev/v2/mcp) has unclosed nested input schemas and oversized tool definitions](https://github.com/firecrawl/firecrawl-mcp-server/issues/899) - 2026-12-24 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw firecrawl/firecrawl-docs just merged "docs(mcp): remove firecrawl_agent and firecrawl_agent_status from MCP docs" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 8. Martin Buhr - Founder & CEO (to verify) @ Tyk Technologies (score 152.9)
- Signal: [docs: Tyk 5.17 MCP identity, governance labels, aggregators and ID-JAG (TAS-125, TAS-123)](https://github.com/TykTechnologies/ai-studio/pull/1796) - 2026-12-23 (agent_interface_shipped)
- Also: [docs(policies): agent policies, managed machines and the setup in the Portal (TAS-100, TAS-101, TAS-102)](https://github.com/TykTechnologies/ai-studio/pull/1944) - 2026-12-24 (agent_docs_work)
- Also: [[2.3.2] fix(mcp): Tyk key changes work by key hash](https://github.com/TykTechnologies/ai-studio/pull/1812) - 2026-12-23 (agent_interface_shipped)
- Also: [fix(mcp): no key hint when the stored key ID cannot be read](https://github.com/TykTechnologies/ai-studio/pull/1877) - 2026-12-23 (agent_interface_shipped)
- Also: [MCP proxy with OR authentication drops the WWW-Authenticate resource_metadata header on 401](https://github.com/TykTechnologies/tyk/issues/9079) - 2026-12-13 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw TykTechnologies/ai-studio just merged "docs: Tyk 5.17 MCP identity, governance labels, aggregators and ID-JAG (TAS-125, TAS-123)" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 9. Igor Lukanin - Developer Relations lead (to verify) @ Cube (score 152.3)
- Signal: [docs: GitHub in the MCP connector directory](https://github.com/cube-js/cube/pull/14321) - 2026-12-22 (agent_interface_shipped)
- Also: [docs: Allow all checkbox for MCP connector tools](https://github.com/cube-js/cube/pull/14407) - 2026-12-23 (agent_interface_shipped)
- Also: [docs: AI through MCP and the Chat API without the AI chat in Cube](https://github.com/cube-js/cube/pull/14453) - 2026-12-23 (agent_interface_shipped)
- Also: [docs: what the warning on a dashboard's agent picker means](https://github.com/cube-js/cube/pull/14472) - 2026-12-23 (agent_docs_work)
- Also: [docs: CSV export of AI requests](https://github.com/cube-js/cube/pull/14466) - 2026-12-23 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw cube-js/cube just merged "docs: GitHub in the MCP connector directory" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 10. Lotte Verheyden - Engineer (inferred from repo activity) @ Langfuse (score 147.8)
- Signal: [docs(gateway): place regional host comments inline in MCP Gateway JSON snippets](https://github.com/langfuse/langfuse-docs/pull/4964) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(gateway): list MCP Gateway and Analytics in the llms.txt index](https://github.com/langfuse/langfuse-docs/pull/4981) - 2026-12-22 (agent_interface_shipped)
- Also: [Docs MCP endpoint (langfuse.com/api/mcp) missing tool titles, annotations, and strict input schemas](https://github.com/langfuse/langfuse/issues/22943) - 2026-12-24 (mcp_in_production_issues)
- Also: [AI Gateway MCP policies: typing a word can still allow whole servers (4.103.0)](https://github.com/langfuse/langfuse/issues/22830) - 2026-12-22 (mcp_in_production_issues)
- Also: [bug(sdk-js): LangfuseVercelAiSdkIntegration drops experimental_decide and experimental_extract telemetry](https://github.com/langfuse/langfuse/issues/21837) - 2026-12-09 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langfuse/langfuse-docs just merged "docs(gateway): place regional host comments inline in MCP Gateway JSON snippets" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 11. Carson Sievert - Senior / staff engineer @ Posit, PBC (score 140.8)
- Signal: [docs(mcp): rewrite the MCP article around the basics and a complete MCP Console app](https://github.com/posit-dev/chatlas/pull/548) - 2026-12-22 (agent_interface_shipped)
- Also: [feat: let OpenAI and Anthropic use remote MCP servers with tool_mcp_connector()](https://github.com/posit-dev/chatlas/pull/561) - 2026-12-22 (agent_interface_shipped)
- Also: [Posit Assistant on Windows: Codex Agent fails on first message because Codex CLI 0.179.0 rejects `tools.view_image`](https://github.com/posit-dev/assistant-feedback/issues/167) - 2026-12-21 (agent_failure_reported)
- Also: [fix(mcp): register all of a server's tools, not just the first page](https://github.com/posit-dev/chatlas/pull/550) - 2026-12-22 (agent_interface_shipped)
- Also: [Codex Agent fails on first message in Posit Assistant in RStudio on Windows: Codex 0.179.0 rejects `tools.view_image`](https://github.com/posit-dev/assistant-feedback/issues/166) - 2026-12-21 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw posit-dev/chatlas just merged "docs(mcp): rewrite the MCP article around the basics and a complete MCP Console app" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 12. João Moura - Founder / exec @ crewAI (score 132.6)
- Signal: [fix(checkpoint): keep keys of tools and MCP servers out of checkpoints](https://github.com/crewAIInc/crewAI/pull/11369) - 2026-12-24 (agent_interface_shipped)
- Also: [perf(mcp): list an agent's mcp servers at once instead of one by one](https://github.com/crewAIInc/crewAI/pull/11280) - 2026-12-22 (agent_interface_shipped)
- Also: [[BUG] A2AServerConfig.auth is documented as defaulting to SimpleTokenAuth, but no auth is applied](https://github.com/crewAIInc/crewAI/issues/11226) - 2026-12-22 (agent_failure_reported)
- Also: [[FEATURE] Docs example: connect CrewAI to hosted Streamable HTTP MCP servers (Magic Hour)](https://github.com/crewAIInc/crewAI/issues/10877) - 2026-12-18 (mcp_in_production_issues)
- Also: [[BUG] OpenAI structured streaming silently drops tool calls in both synchronous and asynchronous completions](https://github.com/crewAIInc/crewAI/issues/10920) - 2026-12-18 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw crewAIInc/crewAI just merged "fix(checkpoint): keep keys of tools and MCP servers out of checkpoints" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 13. Matt Rossman - Engineer (inferred from repo activity) @ Supabase (score 109.1)
- Signal: [feat(framework): trace MCP messages in Braintrust evals](https://github.com/supabase/evals/pull/619) - 2026-12-16 (agent_interface_shipped)
- Also: [SQL editor and CLI: columns with the same name are merged, giving wrong rows](https://github.com/supabase/supabase/issues/55811) - 2026-12-23 (agent_failure_reported)
- Also: [Agents change the connected project when the app belongs to another one](https://github.com/supabase/mcp/issues/790) - 2026-12-23 (agent_failure_reported)
- Also: [chore: require a structured form for community MCP issues](https://github.com/supabase/mcp/pull/736) - 2026-12-16 (agent_interface_shipped)
- Also: [bug(mcp-ui): unreadable issue rows from version skew display 'No issues found' and report 0 issues on reload](https://github.com/supabase/mcp/issues/762) - 2026-12-21 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw supabase/evals just merged "feat(framework): trace MCP messages in Braintrust evals" (2026-12-16). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 14. Thomas Lebeau - Engineer (inferred from repo activity) @ Datadog, Inc. (score 105.0)
- Signal: [chore(repo): Share agent skills through .agents/skills](https://github.com/DataDog/browser-sdk/pull/5482) - 2026-12-22 (agent_interface_shipped)
- Also: [Add Xcode MCP](https://github.com/DataDog/dd-sdk-kotlin-multiplatform/pull/390) - 2026-12-23 (agent_interface_shipped)
- Also: [Add get_change_stories to MCP Server core tools](https://github.com/DataDog/documentation/pull/43276) - 2026-12-21 (agent_interface_shipped)
- Also: [Request: add pyxcp 0.31.1/0.31.2 and zotero-mcp-server 0.18.1 (compromised releases, Dec 2026)](https://github.com/DataDog/malicious-software-packages-dataset/issues/777) - 2026-12-15 (mcp_in_production_issues)
- Also: [Traces(otlp): reconsider the deprecated apm_config.disable_rare_sampler](https://github.com/DataDog/saluki/issues/3630) - 2026-12-02 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw DataDog/browser-sdk just opened "chore(repo): Share agent skills through .agents/skills" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 15. hugocasa - Engineer (inferred from repo activity) @ Windmill Labs, Inc (score 97.1)
- Signal: [feat: limit the role MCP setting to Windmill MCP](https://github.com/windmill-labs/windmill/pull/13389) - 2026-12-22 (agent_interface_shipped)
- Also: [feat: run the user's drafts in AI chat and MCP flow tests](https://github.com/windmill-labs/windmill/pull/13409) - 2026-12-23 (agent_interface_shipped)
- Also: [fix: require aud on external MCP tokens when an audience is set](https://github.com/windmill-labs/windmill/pull/13361) - 2026-12-21 (agent_interface_shipped)
- Also: [AI agent steps should pass MCP tool image results to the model as images, not base64](https://github.com/windmill-labs/windmill/issues/12811) - 2026-12-02 (mcp_in_production_issues)
- Also: [MCP Client call returns truncated tool results](https://github.com/windmill-labs/windmill/issues/12626) - 2026-11-24 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw windmill-labs/windmill just merged "feat: limit the role MCP setting to Windmill MCP" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

