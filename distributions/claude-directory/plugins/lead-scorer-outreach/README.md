# Lead Scorer Outreach for Claude

Connect a Lead Scorer workspace with OAuth to research organizations already in the CRM and define how to qualify them. Nymphar.AI operates the service. Requests and results pass between Claude and the hosted Lead Scorer MCP at `https://mcp.lead-scorer.com/mcp/claude`.

To install the directory edition from its public release branch in Claude Code, run:

```text
/plugin install lead-scorer-outreach --marketplace https://github.com/nymphar-ai/lead-scorer-plugin.git#claude-directory
```

| Task | Tools and effects |
| --- | --- |
| Find an organization | `search_companies` searches saved company records. It returns a company ID, company name, website and industry. |
| Organize companies | `get_company_lists` returns list names, IDs and counts. `get_companies_from_list` pages through company records. `add_companies_to_list` writes membership to a selected workspace list. |
| Define a scoring rubric | `list_products` reads workspace product and targeting descriptions. `create_product` stores a product. `create_scoring_config` creates a rubric and makes it active, replacing the previous active rubric for that product. |

Company records come from the connected workspace. Records may originate from customer imports, public websites and registers, or research providers. This edition supplies organization records and workspace configuration. It has no tools for named-person contact channels, individual activity, personal-session access, sending or publishing. Customer-authored product descriptions and list names may contain information entered by workspace users.

Nymphar.AI processes workspace data on the customer's instructions. The customer is responsible for establishing the legal basis for any personal data it imports. For account administration Nymphar.AI relies on its contract with individual subscribers or its legitimate interest in serving business customers through their authorized representatives. A person can request removal or object to direct marketing by emailing **support@lead-scorer.com**. See the [privacy policy](https://lead-scorer.com/privacy) for sources, purposes and rights.

Try “Show me the companies in my target accounts list” or “Help me define the criteria for my consulting offer.” Company lookup requires existing company records. A new workspace can start by creating a product and its scoring rubric.
