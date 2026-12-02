# Contributing to Fusion MCP Server

Thanks for taking the time to contribute! Bug reports, ideas and pull requests are all welcome.

## Ways to help

- **Report a bug.** Open an [issue](https://github.com/Poyraxx/fusion-advanced-mcp-server/issues/new/choose) with the *Bug report* form. Include your Fusion version, MCP client, the tool call that failed and the relevant files from `mcp_comm/`.
- **Suggest a feature.** Use the *Feature request* form. Describe what you want to do in Fusion, not only what to build.
- **Send code.** See below.

## Development setup

1. Install Autodesk Fusion on Windows or macOS, and Python 3.10+ for the helper scripts.
2. Install the MCP runtime into Fusion's bundled Python:
   ```powershell
   python install_mcp_for_fusion.py --yes
   ```
3. Copy the add-in into Fusion and start it from **Utilities > Add-Ins > Scripts and Add-Ins** (Shift+S):
   ```powershell
   python deploy_addin_to_fusion.py
   ```
4. Check the connection:
   ```powershell
   python client.py --wait-ready --test-connection
   ```

After changing the add-in, run `deploy_addin_to_fusion.py` again and restart `MCPserve` in Fusion.

## Project structure

| Path | Purpose |
|---|---|
| `MCPserve/MCPserve.py` | Add-in entry point (`run` / `stop`) |
| `MCPserve/commands/MCPServerCommand.py` | MCP server: resources, tools, prompts, HTTP transports and the file-based fallback |
| `MCPserve/lib/stable_abi_fix.py` | Supplies `python3.dll` to Fusion's bundled Python |
| `install_mcp_for_fusion.py` | Installs `mcp[cli]` and `uvicorn` into Fusion's Python |
| `deploy_addin_to_fusion.py` | Copies the add-in into Fusion's AddIns folder |
| `client.py` | Smoke-test client (HTTP and file-based) |

## Pull request guidelines

- **One topic per pull request.** Smaller PRs get reviewed faster.
- **Run Fusion API calls on the main thread.** Wrap them with `call_fusion_api(...)` / `execute_on_fusion_thread(...)`; never call `adsk` objects from the server threads directly.
- **Register tools in both places.** Add new tools, resources and prompts to the MCP registration and to the file-based fallback metadata (`TOOL_METADATA`, dispatch tables).
- **Stay version-tolerant.** Support both `mcp` 1.x and 2.x, and look up Fusion API classes that change between releases at runtime (see `electron_cast`).
- **Test inside Fusion.** The `adsk` API only exists in Fusion; syntax checks alone are not enough. Mention the Fusion version you tested with.
- **Style.** Follow the existing Python style (4-space indent, `pathlib.Path` for paths, no hard-coded user folders).

## Commit messages

Start with a short summary line of 72 characters or fewer, written as a command, e.g. `Add capture_viewport tool`. If more detail is needed, add a blank line and then the details.

## Code of conduct

By taking part in this project, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
