# Connect Lansary over MCP

Company intelligence across 29 sectors: 328,000+ companies, each synthesised across 20 dimensions, from one server shared by lansary.com and the defence, aerospace, nuclear, rail, space and construction sites. 54 tools. Free search; API keys get 15 free credits a month, then US$1 for 500 credits; pay per call from $0.002 (lookup, patents, sections) to $0.005 (enrichment by domain), $0.01 (verification, ownership chain), $0.025 (dossier, financial health) and a $0.05 ceiling (Dossier Plus). Bulk matching and company monitoring with signed webhooks are included.

Server: `https://mcp.lansary.com/mcp` (Streamable HTTP). Free tools need no sign-in; paid tools take a Lansary API key or a Lansary account through MCP OAuth (discovery at `https://mcp.lansary.com/.well-known/oauth-authorization-server`, dynamic client registration supported).

**Claude**: add Lansary from the connector directory: https://claude.ai/directory/connectors/lansary , or Settings → Connectors → Add custom connector → `https://mcp.lansary.com/mcp`.

**Cursor** (`~/.cursor/mcp.json`), **Windsurf**, **Cline** and other clients with remote support:

```json
{ "mcpServers": { "lansary": { "url": "https://mcp.lansary.com/mcp" } } }
```

With an API key in the header (clients that support headers):

```json
{ "mcpServers": { "lansary": { "url": "https://mcp.lansary.com/mcp", "headers": { "Authorization": "Bearer lsk_live_..." } } } }
```

**VS Code** (`.vscode/mcp.json`):

```json
{ "servers": { "lansary": { "type": "http", "url": "https://mcp.lansary.com/mcp" } } }
```

**Clients that only speak stdio**: `npx -y mcp-remote https://mcp.lansary.com/mcp`

No key yet? Call the `lansary_get_api_key` tool with your email: the key comes back in the conversation with 15 free credits a month.
