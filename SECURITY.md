# Security Policy

## Supported versions

Only the latest version on the `main` branch receives security fixes.

## What this server can do

The add-in runs an MCP server inside Fusion at `http://127.0.0.1:3000` (Streamable HTTP at `/mcp`, SSE at `/sse`) and a file-based fallback in `mcp_comm/`. Tools such as `execute_fusion_api`, `execute_electronics_api` and `execute_text_command` run arbitrary code and commands inside your Fusion session, with your Fusion account's access to your designs and cloud data.

Keep these points in mind:

- **Only connect MCP clients and agents you trust.** Any client that can reach the server can read, change, export and delete your Fusion data.
- **Keep the server local.** The server binds to `127.0.0.1` only. Do not forward port 3000 or expose it on a network.
- **Review what agents run.** Your MCP client can show you each tool call before it runs. Keep that confirmation on for `execute_fusion_api`, `execute_electronics_api` and `execute_text_command`.

## Reporting a vulnerability

Please **do not open a public issue** for security problems.

Report it privately on GitHub instead: open the repository's **Security** tab and choose **Report a vulnerability**. Include:

- a description of the issue and its impact,
- steps to reproduce or a proof of concept,
- the affected commit or version.

You can expect a first response within a week. When a fix is released, you will be credited in the changelog, unless you prefer not to be.
