# Changelog

All notable changes to Fusion MCP Server are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] — 2026-12-02

### Added
- **Streamable HTTP transport** at `http://127.0.0.1:3000/mcp`, next to the existing SSE endpoint at `/sse`.
- **`capture_viewport`** returns the active viewport as a PNG image, optionally from a standard view (`iso`, `top`, `front`, ...).
- Setup instructions for Claude Code and Codex.

### Fixed
- **MCP SDK 2.x**: the server starts with `mcp` 2.x (`MCPServer`) as well as 1.x (`FastMCP`). Before, the automatic install of the latest `mcp` left the server unable to start.
- **Fusion's Python 3.14 runtime**: the installer and the add-in provide the missing `python3.dll`, so `cryptography` (required by `mcp` 2.x) loads.
- **Generic API bridge**: `execute_fusion_api`, `inspect_fusion_object` and the resources failed on every document because current Fusion removed `adsk.electron.EcadDocument`. Electronics classes are now looked up at runtime.
- `install_mcp_for_fusion.py --yes` no longer waits for Enter at the end.

### Changed
- **License changed from GPL-3.0 to MIT.**

## [1.0.0] — 2026-06-02

### Added
- First public release: Fusion add-in exposing design, sketch, feature, export and Fusion Electronics tools over MCP (SSE), a file-based fallback, a generic Fusion API execution bridge, and automatic installation of the MCP runtime into Fusion's Python.

[1.1.0]: https://github.com/Poyraxx/fusion-advanced-mcp-server/compare/2dfb689...main
[1.0.0]: https://github.com/Poyraxx/fusion-advanced-mcp-server/tree/2dfb689
