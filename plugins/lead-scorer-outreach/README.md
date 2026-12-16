# Lead Scorer Outreach plugin

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-nymphar-ai-lead-scorer-plugin-4b7244bb/badge.svg)](https://www.tensorblock.co/mcp/servers/github-nymphar-ai-lead-scorer-plugin-4b7244bb)

This universal package connects the hosted Lead Scorer MCP and installs the
32 skills for market research, editorial content and prospecting. In the full connector, you can monitor posts and comments on LinkedIn, X and Reddit, prepare replies for review, schedule approved posts for automatic LinkedIn publication, and track sales opportunities from the next call through closing.

- Codex and ChatGPT use `.codex-plugin/plugin.json` and `.mcp.json`.
- Claude Code uses `.claude-plugin/plugin.json` and the same `.mcp.json`.
- Both clients authenticate in the browser through Lead Scorer OAuth. A new
  user can sign up during that flow; no API key or card data is copied into the
  plugin.
- Payments always use a hosted Stripe page. Outreach never sends without an
  explicit human approval.
- Email campaigns inherit the signature configured on their sender account;
  campaign preflight blocks automatic appending when no effective signature exists.

After installation, try asking “Which opportunities have an overdue next step?” or “Use one of my editorial briefs to draft a LinkedIn post for review.”

## What the plugin ships

| Component | Location | Discovery |
| :-------- | :------- | :-------- |
| Claude manifest | `.claude-plugin/plugin.json` | Read on install |
| Codex manifest | `.codex-plugin/plugin.json` | Read on install |
| MCP server | `.mcp.json` | Auto-discovered at plugin root |
| Skills | `skills/<name>/SKILL.md` | Auto-discovered at plugin root |

The MCP entry is a remote Streamable HTTP server at
`https://mcp.lead-scorer.com/mcp`. It carries no credential: the host runs the
OAuth 2.0 flow in the browser on first use and stores the token itself.

The enrichment workflow can discover companies awaiting research and submit a
source-backed website summary plus a separate AI analysis tied to the selected
product and ICP. These writes are free and remain stored in Lead Scorer's
central company context for later campaign drafting.

## Claude Code

Add the public marketplace and install the plugin:

```bash
claude plugin marketplace add nymphar-ai/lead-scorer-plugin
claude plugin install lead-scorer-outreach@lead-scorer
```

Authenticate the namespaced MCP server:

```bash
claude mcp login plugin:lead-scorer-outreach:lead-scorer
```

For a headless host, append `--no-browser`. Verify the install with:

```bash
claude plugin details lead-scorer-outreach
claude mcp list
```

Update or uninstall with:

```bash
claude plugin marketplace update lead-scorer
claude plugin update lead-scorer-outreach@lead-scorer
claude plugin uninstall lead-scorer-outreach
```

## Codex and ChatGPT Desktop

```bash
codex plugin marketplace add nymphar-ai/lead-scorer-plugin --ref main
codex plugin add lead-scorer-outreach@lead-scorer
```

Approve `Lead Scorer Outreach`, authenticate in the browser, then start a new
conversation so the host loads the MCP and all 32 Skills, including the
source-backed freelance talent sourcing workflow, engagement watch setup on
LinkedIn, X and Reddit, the daily engagement review, and the daily content routine that prepares posts, carousels and articles to review.

## Hermes Agent

Hermes Agent loads the 32 skills from this package and connects to the Lead Scorer MCP over HTTPS. Once the plugin is installed and enabled, run `hermes mcp login lead-scorer` in an interactive terminal. Hermes opens the Lead Scorer consent screen and manages the OAuth tokens. [Connect the hosted server directly](../../README.md#use-lead-scorer-in-hermes-agent).

The plugin contains instructions and a remote server declaration. When you use an MCP tool, its inputs go to your connected Lead Scorer workspace. Tools can read and change CRM records, prepare comments, schedule approved posts for publication from a connected LinkedIn account, or use credits for enrichment. The package marks the server untrusted so Hermes requests approval for tools the server declares as writes. You can start by asking to view your editorial calendar.

## Fallback without the plugin

Claude Code can connect the MCP without installing the Skills:

```bash
claude mcp add --transport http --scope user lead-scorer https://mcp.lead-scorer.com/mcp
```

Codex users can add the same Streamable HTTP URL as `lead_scorer` and run
`codex mcp login lead_scorer`. OAuth signup remains the only account-creation
flow; the plugin never contains a credential.

## Receiving skill updates

Use a Git-backed marketplace registration so releases can be fetched. Existing
local-clone installations need a one-time migration. Claude Code users must
enable auto-update for the Lead Scorer marketplace; Codex users can refresh with
`codex plugin marketplace upgrade lead-scorer`. Managed OpenAI workspaces support
daily GitHub marketplace synchronization.

See the [update guide](../../README.md#updating) for migration commands, client
settings, reload instructions, and release checks.

## Maintaining and publishing

The canonical public distribution source is
`https://github.com/nymphar-ai/lead-scorer-plugin`. Keep the version identical
in both plugin manifests and the Claude marketplace entry.

Run the repository checks before publishing:

```bash
python scripts/validate_repository.py
claude plugin validate plugins/lead-scorer-outreach --strict
claude plugin validate .claude-plugin/marketplace.json --strict
```

The Anthropic directory submission dossier lives in `submission/CLAUDE.md` at
the repository root, outside the plugin bundle.
