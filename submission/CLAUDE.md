# Claude directory submission

The directory edition connects to `https://mcp.lead-scorer.com/mcp/claude`. Its source, complete tool list, data disclosures and two skills are in [distributions/claude-directory](../distributions/claude-directory). The default Git marketplace and the OpenAI ZIP have distinct tool sets.

After the MCP endpoint is deployed and verified, release the reviewed subtree to the dedicated branch with a fast-forward push from an up-to-date default branch:

```sh
release=$(git subtree split --prefix=distributions/claude-directory HEAD)
git push origin "$release:refs/heads/claude-directory"
```

The [directory manager](https://claude.ai/directory/manage) tracks `claude-directory`, path `plugins/lead-scorer-outreach`. Keep the data-transmission disclosure enabled, the public privacy policy linked, and the listing consistent with the bundled README. Check the version and policy findings in the portal after each release.
