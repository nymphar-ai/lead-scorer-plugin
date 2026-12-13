# Lead Scorer MCP authentication

| Setting | Value |
| --- | --- |
| MCP endpoint | `https://mcp.lead-scorer.com/mcp` |
| Transport | Streamable HTTP |
| Preferred authentication | OAuth 2.1 using authorization code and PKCE (`S256`) |
| Protected resource metadata | [JSON](https://mcp.lead-scorer.com/.well-known/oauth-protected-resource) |
| OAuth authorization server metadata | [JSON](https://lead-scorer.com/api/auth/.well-known/oauth-authorization-server) |
| Manual fallback | `Authorization: Bearer <MCP_API_KEY>` |

## Connect with OAuth

1. Add the MCP endpoint to an OAuth-capable MCP client. The [connection guide](https://lead-scorer.com/mcp-server) has client-specific instructions.
2. Open the Lead Scorer sign-in page when the client prompts you. Sign in or create a Lead Scorer account, then review and approve the permissions shown on the consent screen.
3. Return to the client and refresh its tool list. For a first check, ask it to list saved lead lists using `get_lead_lists`, a read-only tool.

If the client needs to discover OAuth settings, the endpoint responds to an unauthenticated request with `401 Unauthorized` and a `WWW-Authenticate` bearer challenge. The challenge points to the protected resource metadata and currently advertises `leads:read`. The resource metadata identifies the authorization server. Its metadata supplies the client registration, authorization and token endpoints. The client handles registration, PKCE and token exchange during the connection.

## Connect with an MCP API key

For a client without OAuth, create an MCP API key in your Lead Scorer account using the setup instructions in the [MCP guide](https://lead-scorer.com/docs/mcp). Store it in the client's secret store and pass it in the bearer authorization header when calling the MCP endpoint. Use a separate key per client so access can be managed independently. Keep credentials out of prompts, logs and public configuration files.

## Access and tool approvals

The authenticated workspace's permissions, plan and credit limits apply to MCP calls. Connecting an account grants the permissions shown on the consent screen. The product still applies its approval requirements for operations such as sending outreach and spending credits. If the client reports an expired or revoked authorization, reconnect through the client's authentication flow.
