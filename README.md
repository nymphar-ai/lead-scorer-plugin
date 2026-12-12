# Lead Scorer Outreach plugin

The official public plugin for connecting Codex, ChatGPT and Claude Code to
[Lead Scorer](https://lead-scorer.com).

Use Lead Scorer to follow market conversations, turn what you learn into content, and track sales opportunities through closing.

- **Market monitoring.** Follow posts by topic or creator on LinkedIn, X and Reddit. Read the comments already in a thread, draft a reply in your voice, and choose what to publish.
- **Content.** Turn a signal into an editorial brief and draft a LinkedIn post. Once you approve the post and time, schedule it for automatic publication from your connected LinkedIn account.
- **Prospecting.** Score prospects against the criteria for your product and prepare outreach for review.
- **Sales opportunities.** Review interested replies, plan the next call or meeting, record the deal value and mark the opportunity won or lost when you decide.

These examples use the full hosted connector. The [Claude Directory edition](distributions/claude-directory) focuses on company shortlists and product scoring criteria.

One installation provides:

- the hosted OAuth MCP at `https://mcp.lead-scorer.com/mcp`;
- 32 skills for research, content planning, prospecting, enrichment and outreach;
- source-backed company website summaries and product/ICP-specific AI analysis;
- agent-native account onboarding, Pro subscription and credit top-ups;
- secure hosted email and LinkedIn connection flows;
- account-level sender signatures inherited by campaigns, with preflight protection;
- human approval boundaries before payment, connection, credit use or sending.

The repository contains no API key, OAuth token, Stripe Price ID, card data or
third-party channel credential.

## Install in Claude Code

```bash
claude plugin marketplace add nymphar-ai/lead-scorer-plugin
claude plugin install lead-scorer-outreach@lead-scorer
```

Run `/reload-plugins` or start a new Claude Code session, then ask:

> Show me which sales opportunities need a next step and when I last followed up.

Claude opens the Lead Scorer OAuth flow in the browser. A new user can create
an account there before granting MCP access.

## Install in Codex

```bash
codex plugin marketplace add nymphar-ai/lead-scorer-plugin --ref main
codex plugin add lead-scorer-outreach@lead-scorer
```

Approve the plugin and browser authentication, then start a new Codex task and
ask:

> Turn one of this week’s market signals into a sourced LinkedIn draft for review.

## Use Lead Scorer in Hermes Agent

Connect the hosted MCP with Hermes's built-in OAuth support:

```bash
hermes mcp add lead-scorer --url https://mcp.lead-scorer.com/mcp --auth oauth
```

Sign in to your Lead Scorer workspace when prompted. Open a new Hermes session and ask which approved LinkedIn posts are ready to schedule.

The repository also contains a portable Hermes plugin with all 32 skills. Hermes v1.0.2 validates this package and requires a maintainer review of an existing skill instruction before its default installer accepts it. The [plugin guide](plugins/lead-scorer-outreach/README.md#hermes-agent) describes its permissions and login.

## Install the connector in Gemini CLI

```bash
gemini extensions install https://github.com/nymphar-ai/lead-scorer-plugin
```

Restart Gemini CLI and run `/mcp auth lead-scorer` to sign in to your Lead
Scorer workspace. This extension installs the hosted MCP connector.

## Install the connector in Cline

From Cline CLI, add the hosted server:

```bash
cline mcp install lead-scorer https://mcp.lead-scorer.com/mcp --transport streamable-http --yes
```

Open the Lead Scorer sign-in when Cline asks to authorize the connection.
The server uses your own workspace.

## Install the connector in Kiro

[![Add to Kiro](https://kiro.dev/images/add-to-kiro.svg)](https://kiro.dev/launch/mcp/add?name=lead-scorer&config=%7B%22url%22%3A%22https%3A%2F%2Fmcp.lead-scorer.com%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

Open the link in Kiro and sign in to your Lead Scorer workspace when prompted.
The configuration leaves tool auto-approval empty.

## Fallback: connect only the MCP

Claude Code:

```bash
claude mcp add --transport http --scope user lead-scorer https://mcp.lead-scorer.com/mcp
```

Codex can add the same Streamable HTTP URL as `lead_scorer`, then run:

```bash
codex mcp login lead_scorer
```

The fallback connects the tools but does not install the reviewed Skills.

## Safety model

- Login, signup and OAuth consent happen on Lead Scorer's hosted pages.
- Card data is entered only in Stripe Checkout.
- Email and LinkedIn credentials are entered only in the hosted connection flow.
- A separate explicit approval is required before each checkout or channel connection.
- Campaigns remain drafts until a human reviews and activates them.

## Ryu Marketplace package

The Ryu package includes the same 32 skills and uses Ryu's native OAuth flow to connect to Lead Scorer. Login and consent take place on Lead Scorer's hosted pages.

From the repository root, validate and build the package with Ryu CLI. Use the version in `ryu.package.json` in the archive filename.

```bash
ryu-cli package validate plugins/lead-scorer-outreach
ryu-cli package pack plugins/lead-scorer-outreach io.github.nymphar-ai.lead-scorer-outreach-1.0.26.ryupack
```

For publication, attach the archive to an immutable GitHub release for the source commit. Follow [Ryu's publish-from-GitHub workflow](https://docs.ryuhq.com/docs/extend/develop/extensions/marketplace) with the `plugins/lead-scorer-outreach` package folder.

## Repository layout

```text
.agents/plugins/marketplace.json          Codex marketplace
.claude-plugin/marketplace.json           Claude Code marketplace
plugins/lead-scorer-outreach/
  .codex-plugin/plugin.json               Codex manifest
  .claude-plugin/plugin.json              Claude manifest
  .mcp.json                               Hosted MCP configuration
  manifest.json                           Native Ryu plugin manifest
  ryu.package.json                        Ryu portable package manifest
  assets/                                 Marketplace branding
  skills/                                 32 reviewed Lead Scorer Skills
```

## Updating

Plugin releases use the same semantic version in the plugin manifests,
the Ryu package manifest, and the Claude marketplace entry. The MCP remains hosted by Lead Scorer, so server-side tool
fixes do not require republishing credentials or changing user configuration.

Every change under `plugins/lead-scorer-outreach/skills/` requires a version
increase across those version fields, including changes to supporting files.
CI compares pull requests with their base commit and main pushes with their
previous commit. It rejects skill changes without a strictly newer version.
Publishing a Git tag alone does not update clients following `main`; merge the
skills and version bump into `main` together.

### Codex clients

Register the GitHub marketplace using the installation command above so Codex
can fetch new releases. The `source: local` entry inside our marketplace remains
correct: it points to the plugin within the fetched repository.

Existing users who registered a local clone should migrate once:

```bash
codex plugin marketplace remove lead-scorer
codex plugin marketplace add nymphar-ai/lead-scorer-plugin --ref main
codex plugin add lead-scorer-outreach@lead-scorer
```

Refresh the Git marketplace explicitly when needed:

```bash
codex plugin marketplace upgrade lead-scorer
```

Start a new task after updating; restart the desktop app if it still shows the
old skills. A remote registration makes releases fetchable, but does not promise
an automatic refresh schedule across all Codex clients.

For managed ChatGPT/Codex workspaces, administrators can import the GitHub
marketplace through workspace settings. OpenAI documents daily synchronization
and a **Sync now** control. See [OpenAI marketplace synchronization](https://help.openai.com/en/articles/20001256/).

### Claude Code clients

Third-party marketplaces default to auto-update disabled. Each user should open
`/plugin`, select **Marketplaces**, select **lead-scorer**, and choose
**Enable auto-update**. Organization administrators can instead set
`autoUpdate: true` on the marketplace's `extraKnownMarketplaces` entry in managed
settings. This is a client setting, not a field in our plugin manifest.

Claude updates the installed plugin in the background after startup. Run
`/reload-plugins` when prompted, or start a new session to load the updated skills.
For a manual update:

```bash
claude plugin marketplace update lead-scorer
claude plugin update lead-scorer-outreach@lead-scorer
```

See [Claude Code auto-update settings](https://code.claude.com/docs/en/discover-plugins#configure-auto-updates).

### Release checks

Before opening a pull request, run:

```bash
python scripts/validate_repository.py
python scripts/validate_skill_release.py --base origin/main
python -m unittest discover -s scripts -p 'test_*.py'
claude plugin validate plugins/lead-scorer-outreach --strict
claude plugin validate .claude-plugin/marketplace.json --strict
```

## Claude directory release

The official directory edition supports company research, company lists, products and scoring rubrics. It uses a dedicated MCP route and two skills. The [directory package](distributions/claude-directory/plugins/lead-scorer-outreach/README.md) lists its tools and data handling. See the [release procedure](submission/CLAUDE.md) to update that edition.

## OpenAI directory release

The public OpenAI directory uses a separate submission ZIP built from these same
32 skills and assets. Run `python3 scripts/build_openai_submission.py` and follow
[the OpenAI submission guide](submission/OPENAI.md). Its MCP endpoint is
`https://mcp.lead-scorer.com/mcp/openai`; it uses existing account entitlements
and excludes digital-service purchases. Git marketplace installation alone does
not constitute publication in the OpenAI directory.

## Links

- [MCP documentation](https://lead-scorer.com/mcp-server)
- [Skills library](https://lead-scorer.com/skills)
- [Plugin support](SUPPORT.md)
- [Privacy policy](https://lead-scorer.com/privacy)
- [Terms of service](https://lead-scorer.com/terms)

Audience budget/queue controls, bounded scans and connection degrees require their matching backend/MCP releases; the skill checks availability before use.
