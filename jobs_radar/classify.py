"""Signal E: a company hires people to build AI agents. Read the job ad to tell three cases apart.

  producer  they will expose THEIR product to outside agents: "our MCP server", "inside ChatGPT / Claude",
            "ChatGPT app", "Apps SDK", "agentic commerce", "for our customers"   -> needs Alpic (build, host, test)
  agent_product  a product team builds AI agents into its own SaaS, no MCP yet   -> next step is exposing it
                 to ChatGPT / Claude: Alpic's pitch
  agency    they build agents for THEIR clients (ESN, consultancy)              -> partner / reseller for Alpic
  internal  MCP to wire internal tools or coding agents                         -> weak, nurture only

The verdict comes with the sentence that proves it, so a human can check it in 5 seconds.
"""
import re

PRODUCER = re.compile(
    r"(remote mcp server|our mcp server|mcp server[s]? (?:for|that lets?) (?:our )?(?:customers|users|partners)"
    r"|inside (?:ai assistants|chatgpt|claude|copilot)|(?:in|within) chatgpt|chatgpt apps?|apps sdk|mcp apps?"
    r"|agentic commerce|agent[- ]ready|exposer? (?:nos|notre) (?:api|produit|services?) (?:aux|à des) agents"
    r"|connector directory|annuaire des connecteurs)", re.I)
# Strict on purpose: "nos clients" alone also appears in retailers' and banks' ads.
AGENCY = re.compile(r"(chez nos clients|directement chez (?:nos|les) clients|for our clients|on client sites|"
                    r"accompagnons nos clients|\bESN\b|cabinet de conseil|consulting firm|consultancy)", re.I)
INTERNAL = re.compile(r"(système d'information|\bSI\b|internal (?:tools|data)|nos outils|coding agents?|claude code|cursor|jira|ci/cd)", re.I)
AGENT_PRODUCT = re.compile(r"(équipe agentic|agentic team|capacités agentiques|agentic capabilities|"
                           r"agentic platform team|ai agentic platform|agents? (?:into|in|dans) (?:our|notre) (?:product|produit|platform|plateforme))", re.I)
MCP = re.compile(r"\bmcp\b|model context protocol", re.I)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def classify(text):
    if not MCP.search(text) and not PRODUCER.search(text):
        for s in sentences(text):
            if AGENT_PRODUCT.search(s) and not AGENCY.search(text):
                return "agent_product", s[:220]
        return "no signal", ""
    for s in sentences(text):
        if PRODUCER.search(s):
            return "producer", s[:220]
    is_agency = bool(AGENCY.search(text))
    for s in sentences(text):
        if MCP.search(s):
            return ("agency" if is_agency else "internal"), s[:220]
    return "internal", ""


WEIGHT = {"producer": 10, "agent_product": 6, "agency": 4, "internal": 1, "no signal": 0}

# Who to contact, by class. A job signal points at the hiring manager, not at "the decision maker" in general:
# generic buying-group searches returned HR and marketing heads in testing.
TARGET_TITLES = {
    "producer": ["CTO", "VP Engineering", "Head of AI", "Head of Platform", "Head of Product"],
    "agent_product": ["Head of AI", "Head of AI & Data", "CPO", "Head of Product", "CTO"],
    "agency": ["Head of AI practice", "Head of Data & AI", "Partner", "CEO"],
}
