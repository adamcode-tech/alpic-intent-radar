# Alpic intent radar, 2026-12-25

## 1. Martin Buhr - Founder & CEO (to verify) @ Tyk Technologies (score 285.7)
- Signal: [docs: how a Tyk MCP key follows its App or agent (TAS-125)](https://github.com/TykTechnologies/ai-studio/pull/2027) - 2026-12-25 (agent_interface_shipped)
- Also: [feat(ledger): insights on cache misses, MCP tool definitions and the model of small turns (TAS-105)](https://github.com/TykTechnologies/ai-studio/pull/1978) - 2026-12-24 (agent_interface_shipped)
- Also: [docs: the address an MCP server needs for an App's aggregator (TAS-125)](https://github.com/TykTechnologies/ai-studio/pull/2036) - 2026-12-25 (agent_interface_shipped)
- Also: [docs(changes): portal key warnings and agent registration with a SPIFFE ID (TAS-84)](https://github.com/TykTechnologies/ai-studio/pull/2032) - 2026-12-25 (agent_docs_work)
- Also: [docs: how a Tyk MCP key follows its App or agent (TAS-125)](https://github.com/TykTechnologies/ai-studio/pull/2027) - 2026-12-25 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw TykTechnologies/ai-studio just merged "docs: how a Tyk MCP key follows its App or agent (TAS-125)" (2026-12-25). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 2. Abhi Aiyer - Founder / exec @ Mastra (score 189.2)
- Signal: [feat(mcp): let MCPServer turn off notification subscriptions](https://github.com/mastra-ai/mastra/pull/34431) - 2026-12-24 (agent_interface_shipped)
- Also: [Factory: repository skills fail to load when .claude/skills is a symlink to .agents/skills (SandboxFilesystem has no realpath)](https://github.com/mastra-ai/mastra/issues/34504) - 2026-12-24 (agent_failure_reported)
- Also: [fix(mcp): fall back to dynamic OAuth registration when metadata documents are unsupported](https://github.com/mastra-ai/mastra/pull/34390) - 2026-12-23 (agent_interface_shipped)
- Also: [[BUG] `mastra scorers add` writes `model: openai('gpt-4o-mini')`, which OpenAI shuts down on 14 January 2027](https://github.com/mastra-ai/mastra/issues/34153) - 2026-12-22 (agent_failure_reported)
- Also: [[BUG] Gemini 3/4: buildMessagesFromChunks drops/overwrites tool-call google.thoughtSignature when merging server:GOOGLE_SEARCH_WEB tool-result, causing HTTP 400 on step 2](https://github.com/mastra-ai/mastra/issues/34082) - 2026-12-21 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw mastra-ai/mastra just opened "feat(mcp): let MCPServer turn off notification subscriptions" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 3. Daniel - Docs / Technical writing @ neondatabase (score 165.3)
- Signal: [chore: sync agent skills from upstream](https://github.com/neondatabase/website/pull/7779) - 2026-12-24 (agent_interface_shipped)
- Also: [docs: add AI Gateway guides for 7 more coding agents and chat apps](https://github.com/neondatabase/website/pull/7792) - 2026-12-24 (agent_docs_work)
- Also: [docs: clarify AI Gateway TPM limits, cached tokens, and upstream 429s](https://github.com/neondatabase/website/pull/7806) - 2026-12-25 (agent_docs_work)
- Also: [AI Gateway: GPT models on chat completions reject OpenAI custom tools with `Missing 'function' in the tool specification`](https://github.com/neondatabase/website/issues/7634) - 2026-12-21 (agent_failure_reported)
- Also: [Neon MCP Server is listed on mcpget, endpoint verified](https://github.com/neondatabase/mcp-server-neon/issues/553) - 2026-12-19 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw neondatabase/website just merged "chore: sync agent skills from upstream" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 4. Svetoslav Dekov - Engineer (inferred from repo activity) @ n8n - Workflow Automation (score 160.4)
- Signal: [feat(core): Collapse unsupported MCP workflow previews and test their impact](https://github.com/n8n-io/n8n/pull/48540) - 2026-12-22 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (agent_failure_reported)
- Also: [OpenAI node, Generate Audio: the model dropdown offers only `tts-1` and `tts-1-hd`, and OpenAI shuts both down on 6 January 2027](https://github.com/n8n-io/n8n/issues/48714) - 2026-12-25 (agent_failure_reported)
- Also: [Data Table tool returns only 50 rows without telling the AI Agent, so its answers are wrong](https://github.com/n8n-io/n8n/issues/48568) - 2026-12-23 (agent_failure_reported)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw n8n-io/n8n just merged "feat(core): Collapse unsupported MCP workflow previews and test their impact" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 5. Jiayi-Ye02 - Engineer (inferred from repo activity) @ Agora.io (score 159.8)
- Signal: [docs: add a voice agent to an existing Next.js app with a coding agent](https://github.com/AgoraIO/docs-portal/pull/1779) - 2026-12-23 (agent_docs_work)
- Also: [feat: include English and Chinese page descriptions in Markdown and llms.txt section indexes](https://github.com/AgoraIO/docs-portal/pull/1734) - 2026-12-17 (agent_interface_shipped)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-ts/pull/156) - 2026-12-22 (agent_docs_work)
- Also: [docs(ai): record the region and v2 support decisions](https://github.com/AgoraIO/agora-agents-python/pull/147) - 2026-12-22 (agent_docs_work)
- Also: [[Docs]: Add Fish Audio Realtime-1 Mini and Gemini ASR models for Agents SDK v2.17](https://github.com/AgoraIO/docs-portal/issues/1675) - 2026-12-15 (agent_failure_reported)
- Why now: Docs are being rewritten for agents. Without evals, every docs change is a guess. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Your 2026-12-23 PR "docs: add a voice agent to an existing Next.js app with a coding agent" is rewriting docs for coding agents. We run Claude Code, Codex, Cursor and Gemini CLI against docs like yours and show which tasks pass and where they break.
- Channel: Email + LinkedIn search

## 6. hiba-firecrawl - Engineer (inferred from repo activity) @ Firecrawl (score 148.2)
- Signal: [docs(mcp): remove firecrawl_agent and firecrawl_agent_status from MCP docs](https://github.com/firecrawl/firecrawl-docs/pull/1962) - 2026-12-23 (agent_interface_shipped)
- Also: [docs(mcp): add official Perplexity connector to MCP and Alexandria pages](https://github.com/firecrawl/firecrawl-docs/pull/1957) - 2026-12-22 (agent_interface_shipped)
- Also: [docs(mcp): lead with the server URL, product titles, tool arguments and troubleshooting](https://github.com/firecrawl/firecrawl-docs/pull/1965) - 2026-12-23 (agent_interface_shipped)
- Also: [docs: Cursor is now called Grok Build](https://github.com/firecrawl/firecrawl-docs/pull/1964) - 2026-12-23 (agent_docs_work)
- Also: [Hosted v2 MCP server (mcp.firecrawl.dev/v2/mcp) has unclosed nested input schemas and oversized tool definitions](https://github.com/firecrawl/firecrawl-mcp-server/issues/899) - 2026-12-24 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw firecrawl/firecrawl-docs just merged "docs(mcp): remove firecrawl_agent and firecrawl_agent_status from MCP docs" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 7. Igor Lukanin - Developer Relations lead (to verify) @ Cube (score 144.8)
- Signal: [docs: the skill menus in the Agent skills page](https://github.com/cube-js/cube/pull/14509) - 2026-12-25 (agent_interface_shipped)
- Also: [docs: the skill menus in the Agent skills page](https://github.com/cube-js/cube/pull/14509) - 2026-12-25 (agent_docs_work)
- Also: [docs: Allow all checkbox for MCP connector tools](https://github.com/cube-js/cube/pull/14407) - 2026-12-23 (agent_interface_shipped)
- Also: [docs: Cap AI spend per embedded user](https://github.com/cube-js/cube/pull/14490) - 2026-12-24 (agent_docs_work)
- Also: [docs: the agent in chat starts from a view's default UI filters](https://github.com/cube-js/cube/pull/14500) - 2026-12-25 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw cube-js/cube just opened "docs: the skill menus in the Agent skills page" (2026-12-25). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 8. Mohammad Lareb Zafar - Engineer (inferred from repo activity) @ ClickHouse (score 141.2)
- Signal: [Include code-link staleness (`code_state`, `changed_since`) in `memory.list` entries](https://github.com/ClickHouse/loom/issues/6199) - 2026-12-23 (agent_failure_reported)
- Also: [The MCP fence reads a record of class `unknown` by the record that holds it, and `context.pack` fences its `procedures` and listed-row sections for a row that stores no class](https://github.com/ClickHouse/loom/pull/7330) - 2026-12-25 (agent_interface_shipped)
- Also: [The sync worker reads mapped MCP and HTTP sources with a deadline on every call, error classes kept and every call paced through the shared budget](https://github.com/ClickHouse/loom/pull/7308) - 2026-12-25 (agent_interface_shipped)
- Also: [A memory.get poll whose if_version matches names the row's class, so MCP fences a copied row's type](https://github.com/ClickHouse/loom/pull/7266) - 2026-12-25 (agent_interface_shipped)
- Also: [Strip empty string values from MCP tool schema enums to prevent Gemini API rejection](https://github.com/ClickHouse/loom/issues/6202) - 2026-12-23 (mcp_in_production_issues)
- Why now: A real agent failure is now public on their repo. That is the exact problem Alpic's agent testing reproduces at scale. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Noticed the issue "Include code-link staleness (`code_state`, `changed_since`) in `memory.list` entries" on ClickHouse/loom (2026-12-23): an agent getting your API wrong in public. We can replay that exact task across 4 agents x N runs and tell you which doc/SDK fix makes it pass.
- Channel: Email (GitHub commit email / domain pattern) + X

## 9. Carson Sievert - Senior / staff engineer @ Posit, PBC (score 131.1)
- Signal: [docs(mcp): rewrite the MCP article around the basics and a complete MCP Console app](https://github.com/posit-dev/chatlas/pull/548) - 2026-12-22 (agent_interface_shipped)
- Also: [feat: let OpenAI and Anthropic use remote MCP servers with tool_mcp_connector()](https://github.com/posit-dev/chatlas/pull/561) - 2026-12-22 (agent_interface_shipped)
- Also: [Posit Assistant on Windows: Codex Agent fails on first message because Codex CLI 0.179.0 rejects `tools.view_image`](https://github.com/posit-dev/assistant-feedback/issues/167) - 2026-12-21 (agent_failure_reported)
- Also: [fix(mcp): register all of a server's tools, not just the first page](https://github.com/posit-dev/chatlas/pull/550) - 2026-12-22 (agent_interface_shipped)
- Also: [Codex Agent fails on first message in Posit Assistant in RStudio on Windows: Codex 0.179.0 rejects `tools.view_image`](https://github.com/posit-dev/assistant-feedback/issues/166) - 2026-12-21 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw posit-dev/chatlas just merged "docs(mcp): rewrite the MCP article around the basics and a complete MCP Console app" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 10. João Moura - Founder / exec @ crewAI (score 126.0)
- Signal: [fix(checkpoint): keep keys of tools and MCP servers out of checkpoints](https://github.com/crewAIInc/crewAI/pull/11369) - 2026-12-24 (agent_interface_shipped)
- Also: [[BUG] A2AServerConfig.auth is documented as defaulting to SimpleTokenAuth, but no auth is applied](https://github.com/crewAIInc/crewAI/issues/11226) - 2026-12-22 (agent_failure_reported)
- Also: [perf(mcp): list an agent's mcp servers at once instead of one by one](https://github.com/crewAIInc/crewAI/pull/11280) - 2026-12-22 (agent_interface_shipped)
- Also: [[FEATURE] Docs example: connect CrewAI to hosted Streamable HTTP MCP servers (Magic Hour)](https://github.com/crewAIInc/crewAI/issues/10877) - 2026-12-18 (mcp_in_production_issues)
- Also: [[BUG] OpenAI structured streaming silently drops tool calls in both synchronous and asynchronous completions](https://github.com/crewAIInc/crewAI/issues/10920) - 2026-12-18 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw crewAIInc/crewAI just merged "fix(checkpoint): keep keys of tools and MCP servers out of checkpoints" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 11. Baihao Wang - Engineer (inferred from repo activity) @ LangChain (score 115.9)
- Signal: [release(mcp-adapters): 1.1.5](https://github.com/langchain-ai/langchainjs/pull/12643) - 2026-12-23 (agent_interface_shipped)
- Also: [`langchain.mcp`: MCP tool keeps running on the server after the client disconnects](https://github.com/langchain-ai/langchain/issues/42616) - 2026-12-23 (mcp_in_production_issues)
- Also: [[integration]: Carbium (@carbium/mcp)](https://github.com/langchain-ai/docs/issues/9249) - 2026-12-24 (mcp_in_production_issues)
- Also: [fix(code): report cancelled MCP OAuth logins](https://github.com/langchain-ai/deepagents/pull/8835) - 2026-12-23 (agent_interface_shipped)
- Also: [fix(langchain): avoid spinning during MCP cancellation](https://github.com/langchain-ai/langchain/pull/42618) - 2026-12-23 (agent_interface_shipped)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langchain-ai/langchainjs just merged "release(mcp-adapters): 1.1.5" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 12. Mikyo King - Engineer (inferred from repo activity) @ Arize AI (score 109.8)
- Signal: [docs: Audit and update llms.txt](https://github.com/Arize-ai/phoenix/pull/19113) - 2026-12-23 (agent_interface_shipped)
- Also: [[BUG]: Eleven onboarding snippets on the project page pin `gpt-4o-mini`, which OpenAI shuts down on 14 January 2027](https://github.com/Arize-ai/phoenix/issues/19047) - 2026-12-22 (agent_failure_reported)
- Also: [[BUG]: MCP tool schemas omit the title field for agent sessions](https://github.com/Arize-ai/phoenix/issues/19010) - 2026-12-21 (mcp_in_production_issues)
- Also: [Preview Phoenix MCP server changes in pull request artifacts](https://github.com/Arize-ai/phoenix/issues/19001) - 2026-12-20 (mcp_in_production_issues)
- Also: [Clarify JSON Schema traversal in MCP title cleanup](https://github.com/Arize-ai/phoenix/issues/19020) - 2026-12-21 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw Arize-ai/phoenix just merged "docs: Audit and update llms.txt" (2026-12-23). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 13. Fahreddin Özcan - Engineer (inferred from repo activity) @ Upstash (score 105.8)
- Signal: [CTX7-4951: Show the 2,000-call Free quota in the docs and MCP sign-in messages](https://github.com/upstash/context7/pull/4372) - 2026-12-25 (agent_interface_shipped)
- Also: [CTX7-4940: Treat placeholder API keys as no key in the MCP server](https://github.com/upstash/context7/pull/4369) - 2026-12-25 (agent_interface_shipped)
- Also: [CTX7-4822: Give MCP task clients a first code index sooner](https://github.com/upstash/context7/pull/4325) - 2026-12-22 (agent_interface_shipped)
- Also: [Remote MCP tools/list: 'MUST call this' steering wording & missing additionalProperties: false](https://github.com/upstash/context7/issues/4356) - 2026-12-24 (mcp_in_production_issues)
- Also: [[Bug] Remote MCP tools/list response stalls at ~16 KB when experimental tools are enabled](https://github.com/upstash/context7/issues/4294) - 2026-12-20 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw upstash/context7 just opened "CTX7-4951: Show the 2,000-call Free quota in the docs and MCP sign-in messages" (2026-12-25). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 14. hugocasa - Engineer (inferred from repo activity) @ Windmill Labs, Inc (score 99.7)
- Signal: [feat: limit the role MCP setting to Windmill MCP](https://github.com/windmill-labs/windmill/pull/13389) - 2026-12-22 (agent_interface_shipped)
- Also: [feat: run the user's drafts in AI chat and MCP flow tests](https://github.com/windmill-labs/windmill/pull/13409) - 2026-12-23 (agent_interface_shipped)
- Also: [fix: require aud on external MCP tokens when an audience is set](https://github.com/windmill-labs/windmill/pull/13361) - 2026-12-21 (agent_interface_shipped)
- Also: [feature: Add Kling AI (Global & China) Remote MCP presets to MCP_REGISTRY](https://github.com/windmill-labs/windmill/issues/13443) - 2026-12-25 (mcp_in_production_issues)
- Also: [AI agent steps should pass MCP tool image results to the model as images, not base64](https://github.com/windmill-labs/windmill/issues/12811) - 2026-12-02 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw windmill-labs/windmill just merged "feat: limit the role MCP setting to Windmill MCP" (2026-12-22). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 15. Matt Rossman - Engineer (inferred from repo activity) @ Supabase (score 87.1)
- Signal: [feat(core): run Pi evals with optional MCP Apps support](https://github.com/supabase/evals/pull/631) - 2026-12-24 (agent_interface_shipped)
- Also: [SQL editor and CLI: columns with the same name are merged, giving wrong rows](https://github.com/supabase/supabase/issues/55811) - 2026-12-23 (agent_failure_reported)
- Also: [Agents change the connected project when the app belongs to another one](https://github.com/supabase/mcp/issues/790) - 2026-12-23 (agent_failure_reported)
- Also: [bug(mcp-ui): unreadable issue rows from version skew display 'No issues found' and report 0 issues on reload](https://github.com/supabase/mcp/issues/762) - 2026-12-21 (mcp_in_production_issues)
- Also: [bug(mcp-ui): refreshing ShowIssues leaves stale severity and counts in selected model context and Review handoff](https://github.com/supabase/mcp/issues/760) - 2026-12-21 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 6 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw supabase/evals just opened "feat(core): run Pi evals with optional MCP Apps support" (2026-12-24). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

