# cad-inspect

**Status:** one tool, `inspect_dimensions`, which serves as the placeholder. Further tools are built only when a judge asks for one in a tool proposal (D36 in `docs/decisions.md`).

The server is a uv project: `src/cad_inspect/server.py`, using MCP Python SDK 2.3.0 (`MCPServer`). Dependencies are pinned in `pyproject.toml` and `uv.lock`.

## Use and development

| What | Command (from `tools/cad-inspect/`) |
|---|---|
| Install locally | `uv sync` |
| Run the tests | `uv run pytest`. The FCStd test is skipped without FreeCAD |
| Run the server against a folder | `CAD_INSPECT_ROOT=/path/to/folder uv run cad-inspect`. It speaks MCP over stdio |
| Try it interactively in a browser | `npx @modelcontextprotocol/inspector -e CAD_INSPECT_ROOT=$PWD/../.. -- uv run cad-inspect` |
| Build the image (from the repo root) | `docker build -f docker/inspect.Dockerfile -t agentic-cad/inspect tools/cad-inspect`. This needs `agentic-cad/freecad` built first. The image installs this package from `pyproject.toml` |
| Run all tests in the image, FCStd included (from the repo root) | `docker run --rm -v "$PWD/tools/cad-inspect/tests":/tests:ro --entrypoint sh agentic-cad/inspect -c "pip install -q --break-system-packages pytest && python3 -m pytest -q -p no:cacheprovider /tests"` |

On the host, FCStd inputs fail because FreeCAD isn't installed there. Everything else works the same as in the image.

Claude Code starts the image from `.mcp.json`, with the repo mounted **read-only** at `/work`. The session must be started from the repo root.

`cad-inspect` is a fixed set of measuring and viewing tools for CAD outputs, served as an MCP server from a Docker image. It's how the judge (`/cad-eval`) checks a design **without writing or running code** (D16, D22). The builder can use it too.

## Why it exists

- The judge reviews designs only through the parametric file, the STL and images, never through code.
- Some checks can't be judged by eye, such as a 0.1–0.2 mm clearance. They need exact measurements.
- Fixed tools, written once and reviewed by Louis, keep what an agent can do under control. That's the first step towards agents that don't need to write code at all.

## Tools

All paths are relative to the repo root, which is mounted into the container. Lengths are in millimetres.

Only the tool marked ✅ exists. The rest are **candidates**: early guesses kept for reference, not commitments. A tool gets built only when a judge's proposal asks for it, after review (D36). The proposal may well differ from the guess here.

| Tool | Input | Returns | Used for |
|---|---|---|---|
| `inspect_dimensions` ✅ | A mesh (STL/OBJ/PLY/3MF) or FCStd path | Bounding box (min, max, size), volume (null if the mesh isn't watertight), surface area, number of bodies. For FCStd, only top-level solids count | Overall size; "unchanged" checks against a reference |
| `inspect_solid` | STL path | Watertight?, number of bodies, any non-manifold edges | Printability: a watertight single solid |
| `measure_gap` | Two mesh paths (each with an optional placement) | Minimum distance, or overlap volume if they intersect, plus where it occurs | Clearances, interference, seating |
| `render_views` | Mesh path(s), list of views | PNG paths: iso, front, top, bottom, ... | Visual review of the parts and the assembly |
| `render_section` | Mesh path(s), a plane (point + normal) | PNG path of the cross-section | Seeing interfaces, holes and walls inside the part |
| `read_parameters` | FCStd path | Spreadsheet parameters (name, value, description) and features (label, type, description) | Reading the design intent |
| `overhang_report` | STL path, build direction, angle limit | Area above the overhang limit, and where it is | Printing without supports |

## Adding a tool

1. A judge's proposal (`experiments/<name>/runs/<run>/eval/tool-requests/<tool>.md`) is reviewed with Louis.
2. Generalize it: it must work for any part, not just the one that prompted it. If an existing tool can be extended instead, extend it.
3. Implement it in `server.py`, following the same rules: a fixed purpose, a read-only, checked path, and `ToolError` for anticipated failures. Add tests.
4. Rebuild the image, then rerun the judge fresh.

## Runtime (planned)

- **Docker image:** `docker/inspect.Dockerfile` → `agentic-cad/inspect`. It builds `FROM agentic-cad/freecad` (Debian trixie, FreeCAD 1.0.0, trimesh) and adds the MCP server. Docker Desktop must be running.
- **Connection:** registered in the repo's `.mcp.json` as a stdio server, launched with `docker run -i --rm -v <repo>:/work agentic-cad/inspect`.
- **Builds use the FreeCAD image underneath this one**, so the builder and the judge always run the same FreeCAD version. How the builder calls it is in `knowledge/tools/freecad.md`.

## Security

- The repo is mounted read-only, and every path is resolved and refused if it points outside the repo, has the wrong file type or doesn't exist. The render tools will need one writable output folder, which will be added with them.
- Anticipated failures raise `ToolError`, so the caller sees the reason (e.g. "outside the repository"). Any other exception shows only "Error executing tool".
- Each tool does one fixed thing. No tool accepts code or arbitrary expressions to run.
- Louis reviews every tool before it's used.
