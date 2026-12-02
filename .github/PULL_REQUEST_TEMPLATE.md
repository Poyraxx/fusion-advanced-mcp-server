## What does this change?

<!-- A short description. Link the issue it fixes, for example "Fixes #12". -->

## How was it tested?

- [ ] `python -m py_compile` passes for the changed files
- [ ] Ran the add-in inside Fusion and called the changed tools (which Fusion version?)
- [ ] `python client.py --wait-ready --test-connection` passes

## Checklist

- [ ] Fusion API calls run on Fusion's main thread (through `call_fusion_api`)
- [ ] New tools, resources or prompts are registered in both the MCP server and the file-based fallback metadata
- [ ] Works with both `mcp` 1.x and 2.x
- [ ] README updated if behavior or tools changed
