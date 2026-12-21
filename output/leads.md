# Alpic intent radar, 2026-12-21

## 1. Svetoslav Dekov - Engineer (inferred from repo activity) @ n8n - Workflow Automation (score 243.8)
- Signal: [docs: Explain how to refresh stale MCP tools in ChatGPT (N8N-12362)](https://github.com/n8n-io/n8n-docs/pull/5998) - 2026-12-18 (agent_interface_shipped)
- Also: [[BUG] get_node_types mcp tool returns one merged type for custom/community nodes with multiple versions (ignores @version conditions)](https://github.com/n8n-io/n8n/issues/48177) - 2026-12-18 (agent_failure_reported)
- Also: [feat(core, editor): Add interactive apps to custom MCP servers](https://github.com/n8n-io/n8n/pull/48314) - 2026-12-21 (agent_interface_shipped)
- Also: [feat(core, editor)!: Rebuild instance MCP around scoped operations](https://github.com/n8n-io/n8n/pull/48257) - 2026-12-19 (agent_interface_shipped)
- Also: [Microsoft Teams Agent integration fails because threadId exceeds PostgreSQL VARCHAR(255) limit](https://github.com/n8n-io/n8n/issues/48176) - 2026-12-18 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw n8n-io/n8n-docs just merged "docs: Explain how to refresh stale MCP tools in ChatGPT (N8N-12362)" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 2. Jannik Maierhöfer - Engineer (inferred from repo activity) @ Langfuse (score 236.9)
- Signal: [docs(gateway): describe the AI Gateway beyond OpenAI and Anthropic in llms.txt and the self-hosting guide](https://github.com/langfuse/langfuse-docs/pull/4935) - 2026-12-21 (agent_interface_shipped)
- Also: [docs(resources): add Pydantic AI observability and evals guide](https://github.com/langfuse/langfuse-docs/pull/4945) - 2026-12-21 (agent_docs_work)
- Also: [docs(resources): add Langfuse AI Gateway vs. LiteLLM Proxy guide](https://github.com/langfuse/langfuse-docs/pull/4942) - 2026-12-21 (agent_docs_work)
- Also: [docs(resources): add TypeScript LLM CI regression gates guide](https://github.com/langfuse/langfuse-docs/pull/4939) - 2026-12-21 (agent_docs_work)
- Also: [bug(sdk-js): LangfuseVercelAiSdkIntegration drops experimental_decide and experimental_extract telemetry](https://github.com/langfuse/langfuse/issues/21837) - 2026-12-09 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langfuse/langfuse-docs just opened "docs(gateway): describe the AI Gateway beyond OpenAI and Anthropic in llms.txt and the sel" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 3. Daniel - Docs / Technical writing @ neondatabase (score 217.7)
- Signal: [docs: remove last-used claims from coding agent AI Gateway guides](https://github.com/neondatabase/website/pull/7611) - 2026-12-18 (agent_docs_work)
- Also: [docs: add a supported agents catalog to the AI Gateway coding agents page](https://github.com/neondatabase/website/pull/7640) - 2026-12-21 (agent_docs_work)
- Also: [docs: add a coding agents hub to AI Gateway and link the agent guides](https://github.com/neondatabase/website/pull/7639) - 2026-12-21 (agent_docs_work)
- Also: [fix: serve every agent skill file under the .well-known aliases](https://github.com/neondatabase/website/pull/7624) - 2026-12-18 (agent_interface_shipped)
- Also: [AI Gateway: GPT models on chat completions reject OpenAI custom tools with `Missing 'function' in the tool specification`](https://github.com/neondatabase/website/issues/7634) - 2026-12-21 (agent_failure_reported)
- Why now: Docs are being rewritten for agents. Without evals, every docs change is a guess. Evidence: 9 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Your 2026-12-18 PR "docs: remove last-used claims from coding agent AI Gateway guides" is rewriting docs for coding agents. We run Claude Code, Codex, Cursor and Gemini CLI against docs like yours and show which tasks pass and where they break.
- Channel: Email (GitHub commit email / domain pattern) + X

## 4. Mohammad Lareb Zafar - Engineer (inferred from repo activity) @ ClickHouse (score 183.4)
- Signal: [The docs say a call without a token names its org on any server that is not single-user, MCP open mode included](https://github.com/ClickHouse/loom/pull/5654) - 2026-12-21 (agent_interface_shipped)
- Also: [docs: fix llms.txt shared-memory link and expand U5/U6 guides](https://github.com/ClickHouse/loom/pull/5620) - 2026-12-21 (agent_interface_shipped)
- Also: [Every op is reachable over MCP under the reply ceiling, and a person preview names one sample turn whatever the read order](https://github.com/ClickHouse/loom/pull/5722) - 2026-12-21 (agent_interface_shipped)
- Also: [`saveWindow` starts the brief hand-off past its deadline when its timer fires early](https://github.com/ClickHouse/loom/issues/4807) - 2026-12-17 (agent_failure_reported)
- Also: [Expose Postgres JWT providers and MCP access in the CLI (#1635)](https://github.com/ClickHouse/clickhousectl/issues/1639) - 2026-12-21 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw ClickHouse/loom just merged "The docs say a call without a token names its org on any server that is not single-user, M" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 5. Igor Lukanin - Developer Relations lead (to verify) @ Cube (score 174.2)
- Signal: [docs: Move dialog, workspace search and MCP interactive view screenshots](https://github.com/cube-js/cube/pull/14212) - 2026-12-19 (agent_interface_shipped)
- Also: [docs: MCP connector tool titles, badges and search](https://github.com/cube-js/cube/pull/14141) - 2026-12-19 (agent_interface_shipped)
- Also: [docs: MCP server tools go by snake_case names](https://github.com/cube-js/cube/pull/14118) - 2026-12-19 (agent_interface_shipped)
- Also: [docs: SQL parameters in the Workbook Agent](https://github.com/cube-js/cube/pull/14266) - 2026-12-21 (agent_docs_work)
- Also: [docs: Dashboard Agent page rewrite](https://github.com/cube-js/cube/pull/14242) - 2026-12-19 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw cube-js/cube just merged "docs: Move dialog, workspace search and MCP interactive view screenshots" (2026-12-19). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 6. Mason Daugherty - Engineer @ LangChain (score 173.0)
- Signal: [fix(code): keep conversation state out of the MCP tool middleware's trace span](https://github.com/langchain-ai/deepagents/pull/8666) - 2026-12-21 (agent_interface_shipped)
- Also: [feat(code): show deferred MCP tools in `dcode tools list`](https://github.com/langchain-ai/deepagents/pull/8633) - 2026-12-20 (agent_interface_shipped)
- Also: [fix(code): audit a fresh session with deferred MCP tools in `/context-doctor`](https://github.com/langchain-ai/deepagents/pull/8631) - 2026-12-20 (agent_interface_shipped)
- Also: [[deepagents]: Browser use: worked example of Playwright MCP on a remote CDP browser](https://github.com/langchain-ai/docs/issues/8836) - 2026-12-15 (mcp_in_production_issues)
- Also: [Incompatibility in dependencies between mcp >= 2.3 and pydantic <=2.10](https://github.com/langchain-ai/langchain/issues/42488) - 2026-12-15 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 9 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw langchain-ai/deepagents just merged "fix(code): keep conversation state out of the MCP tool middleware's trace span" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 7. Mikyo King - Engineer (inferred from repo activity) @ Arize AI (score 171.0)
- Signal: [docs: merge the agent framework pages into code-backed pages](https://github.com/Arize-ai/phoenix/pull/18975) - 2026-12-19 (agent_docs_work)
- Also: [docs: merge the LLM provider pages into code-backed pages](https://github.com/Arize-ai/phoenix/pull/18974) - 2026-12-19 (agent_docs_work)
- Also: [docs: Audit and update llms.txt](https://github.com/Arize-ai/phoenix/pull/18836) - 2026-12-16 (agent_interface_shipped)
- Also: [[BUG]: MCP tool schemas omit the title field for agent sessions](https://github.com/Arize-ai/phoenix/issues/19010) - 2026-12-21 (mcp_in_production_issues)
- Also: [Preview Phoenix MCP server changes in pull request artifacts](https://github.com/Arize-ai/phoenix/issues/19001) - 2026-12-20 (mcp_in_production_issues)
- Why now: Docs are being rewritten for agents. Without evals, every docs change is a guess. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Your 2026-12-19 PR "docs: merge the agent framework pages into code-backed pages" is rewriting docs for coding agents. We run Claude Code, Codex, Cursor and Gemini CLI against docs like yours and show which tasks pass and where they break.
- Channel: Email (GitHub commit email / domain pattern) + X

## 8. Fahreddin Özcan - Engineer (inferred from repo activity) @ Upstash (score 160.7)
- Signal: [CTX7-4696: Expose optional enclosing declarations in MCP grep](https://github.com/upstash/context7/pull/4246) - 2026-12-17 (agent_interface_shipped)
- Also: [Deploy local MCP servers with a guided CLI, dashboard and tool docs](https://github.com/upstash/mcp-box/pull/6) - 2026-12-21 (agent_interface_shipped)
- Also: [CTX7-4779: Explain scan limits for short grep patterns in MCP](https://github.com/upstash/context7/pull/4315) - 2026-12-21 (agent_interface_shipped)
- Also: [[Bug] Remote MCP tools/list response stalls at ~16 KB when experimental tools are enabled](https://github.com/upstash/context7/issues/4294) - 2026-12-20 (mcp_in_production_issues)
- Also: [CTX7-4648: Guide agents by intent with the full experimental MCP catalog](https://github.com/upstash/context7/pull/4219) - 2026-12-16 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw upstash/context7 just merged "CTX7-4696: Expose optional enclosing declarations in MCP grep" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 9. Lukas Masuch - Engineer (inferred from repo activity) @ Streamlit (score 158.5)
- Signal: [[docs] Reduce tokens the bundled agent skill loads per task](https://github.com/streamlit/streamlit/pull/18437) - 2026-12-18 (agent_interface_shipped)
- Also: [[docs] Reduce tokens the bundled agent skill loads per task](https://github.com/streamlit/streamlit/pull/18437) - 2026-12-18 (agent_docs_work)
- Also: [[docs] Shrink the bundled agent skill's routing section](https://github.com/streamlit/streamlit/pull/18447) - 2026-12-19 (agent_docs_work)
- Also: [[feature] Draw maps in the MCP Apps view with raster tiles](https://github.com/streamlit/streamlit/pull/18443) - 2026-12-18 (agent_interface_shipped)
- Also: [[feature] Run the frontend as an MCP Apps view from the CDN](https://github.com/streamlit/streamlit/pull/18442) - 2026-12-18 (agent_interface_shipped)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_docs_work, agent_interface_shipped).
- Opener: Saw streamlit/streamlit just merged "[docs] Reduce tokens the bundled agent skill loads per task" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 10. Irfan - Engineer @ Kestra (score 152.7)
- Signal: [fix(docs): render llms-full.txt through the docs Markdown pipeline](https://github.com/kestra-io/docs/pull/6786) - 2026-12-21 (agent_interface_shipped)
- Also: [fix(docs): render llms-full.txt through the docs Markdown pipeline](https://github.com/kestra-io/docs/pull/6786) - 2026-12-21 (agent_docs_work)
- Also: [List the plugin in Anthropic's and OpenAI's plugin directories](https://github.com/kestra-io/agent-skills/issues/72) - 2026-12-10 (agent_failure_reported)
- Also: [[MCP Trigger] Allow Approval task to tell agent that human approval is needed](https://github.com/kestra-io/kestra/issues/23937) - 2026-12-17 (mcp_in_production_issues)
- Also: [MCP Connect tab: Codex config won't load, Cursor auth isn't expanded](https://github.com/kestra-io/kestra/issues/23421) - 2026-12-03 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 5 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw kestra-io/docs just merged "fix(docs): render llms-full.txt through the docs Markdown pipeline" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 11. Developers Digest - Engineer @ Firecrawl (score 142.5)
- Signal: [feat: rename Vault MCP tools to firecrawl_alexandria_{save,status,remix}](https://github.com/firecrawl/firecrawl-mcp-server/pull/872) - 2026-12-18 (agent_interface_shipped)
- Also: [docs(mcp): lead Get Started with Claude Code setup and add an FAQ](https://github.com/firecrawl/firecrawl-docs/pull/1920) - 2026-12-16 (agent_interface_shipped)
- Also: [feat(mcp): preserve _meta on tools/call results and Vault status/remix details](https://github.com/firecrawl/firecrawl-mcp-server/pull/850) - 2026-12-15 (agent_interface_shipped)
- Also: [docs(mcp): lead Get Started with Claude Code setup and add an FAQ](https://github.com/firecrawl/firecrawl-docs/pull/1920) - 2026-12-16 (agent_docs_work)
- Also: [Submitting ClickHouse Loom (self-hosted MCP context plane) to DevDex Eval](https://github.com/firecrawl/benchmark-devdex/issues/24) - 2026-12-19 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw firecrawl/firecrawl-mcp-server just merged "feat: rename Vault MCP tools to firecrawl_alexandria_{save,status,remix}" (2026-12-18). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

## 12. Alex Alderman Webb - Engineer (inferred from repo activity) @ Sentry (score 135.2)
- Signal: [test(mcp): Drop error message assertions](https://github.com/getsentry/sentry-python/pull/8593) - 2026-12-21 (agent_interface_shipped)
- Also: [feat(mcp): Record the project IDs of each side quest](https://github.com/getsentry/toolkit/pull/3416) - 2026-12-21 (agent_interface_shipped)
- Also: [Vercel AI: execute_tool spans stay "ok" when an MCP tool returns isError: true (while Sentry's own mcp.server span says error)](https://github.com/getsentry/sentry-javascript/issues/27580) - 2026-12-17 (mcp_in_production_issues)
- Also: [fix(mcp): Name the right crons settings in the crons tip](https://github.com/getsentry/toolkit/pull/3386) - 2026-12-18 (agent_interface_shipped)
- Also: [Bundled Pi model catalog outdated](https://github.com/getsentry/warden/issues/661) - 2026-12-15 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw getsentry/sentry-python just merged "test(mcp): Drop error message assertions" (2026-12-21). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 13. Jiayi-Ye02 - Engineer (inferred from repo activity) @ Agora.io (score 132.8)
- Signal: [feat: include English and Chinese page descriptions in Markdown and llms.txt section indexes](https://github.com/AgoraIO/docs-portal/pull/1734) - 2026-12-17 (agent_interface_shipped)
- Also: [[Docs]: Add Fish Audio Realtime-1 Mini and Gemini ASR models for Agents SDK v2.17](https://github.com/AgoraIO/docs-portal/issues/1675) - 2026-12-15 (agent_failure_reported)
- Also: [docs: add a voice agent to an existing app with AI coding assistants](https://github.com/AgoraIO/docs-portal/pull/1733) - 2026-12-17 (agent_docs_work)
- Also: [[P2] V3: Assess direct MCP tools for V3 Platform operations](https://github.com/AgoraIO/cli/issues/108) - 2026-12-18 (mcp_in_production_issues)
- Also: [[Docs]: Review English Analytics MCP setup and verification fixes (#1630)](https://github.com/AgoraIO/docs-portal/issues/1632) - 2026-12-09 (agent_failure_reported)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw AgoraIO/docs-portal just merged "feat: include English and Chinese page descriptions in Markdown and llms.txt section index" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 14. Heston Hoffman - Engineer (inferred from repo activity) @ Datadog, Inc. (score 129.4)
- Signal: [[DOCS-16702] Update Access Control for MCP](https://github.com/DataDog/documentation/pull/43147) - 2026-12-17 (agent_interface_shipped)
- Also: [Add Datadog MCP server configuration](https://github.com/DataDog/dd-sdk-kotlin-multiplatform/pull/380) - 2026-12-17 (agent_interface_shipped)
- Also: [Give AI agents the MCP Server endpoint near the top of the MCP pages](https://github.com/DataDog/documentation/pull/43214) - 2026-12-18 (agent_interface_shipped)
- Also: [Request: add pyxcp 0.31.1/0.31.2 and zotero-mcp-server 0.18.1 (compromised releases, Dec 2026)](https://github.com/DataDog/malicious-software-packages-dataset/issues/777) - 2026-12-15 (mcp_in_production_issues)
- Also: [[APPSEC-72656] Document AI Guard MCP tool-call evaluation](https://github.com/DataDog/documentation/pull/43256) - 2026-12-21 (agent_docs_work)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 8 agent-related PRs/issues in 30 days (agent_docs_work, agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw DataDog/documentation just merged "[DOCS-16702] Update Access Control for MCP" (2026-12-17). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email + LinkedIn search

## 15. João Moura - Founder / exec @ crewAI (score 129.4)
- Signal: [feat(mcp): replace the mcp sdk with crewai's own client](https://github.com/crewAIInc/crewAI/pull/11059) - 2026-12-20 (agent_interface_shipped)
- Also: [Docs: llm/tool hooks guide examples fail (missing imports, removed decorators)](https://github.com/crewAIInc/crewAI/issues/10564) - 2026-12-14 (agent_failure_reported)
- Also: [[BUG] OpenAI structured streaming silently drops tool calls in both synchronous and asynchronous completions](https://github.com/crewAIInc/crewAI/issues/10920) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] Non-streaming OpenAI Responses calls silently return empty text and update conversation state when status is failed](https://github.com/crewAIInc/crewAI/issues/10907) - 2026-12-18 (agent_failure_reported)
- Also: [[BUG] MCP tool calls fail when an argument has format date-time, date, uri or uuid](https://github.com/crewAIInc/crewAI/issues/11102) - 2026-12-20 (mcp_in_production_issues)
- Why now: They just put engineering time into an agent-facing surface, but nothing in the repo shows they measure whether agents actually succeed with it. Evidence: 7 agent-related PRs/issues in 30 days (agent_failure_reported, agent_interface_shipped, mcp_in_production_issues).
- Opener: Saw crewAIInc/crewAI just merged "feat(mcp): replace the mcp sdk with crewai's own client" (2026-12-20). Curious: once it's live, how will you know if Claude Code or Cursor actually complete tasks with it?
- Channel: Email (GitHub commit email / domain pattern) + X

