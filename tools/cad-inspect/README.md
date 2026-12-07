# cad-inspect

**Status:** design only. Nothing has been built yet. Build order steps 2–4 are in `docs/decisions.md`.

`cad-inspect` is a fixed set of measuring and viewing tools for CAD outputs, served as an MCP server from a Docker image. It's how the judge (`/cad-eval`) checks a design **without writing or running code** (D16, D22). The builder can use it too.

## Why it exists

- The judge reviews designs only through the parametric file, the STL and images, never through code.
- Some checks can't be judged by eye, such as a 0.1–0.2 mm clearance. They need exact measurements.
- Fixed tools, written once and reviewed by Louis, keep what an agent can do under control. That's the first step towards agents that don't need to write code at all.

## Planned tools

All paths are relative to the repo root, which is mounted into the container. Lengths are in millimetres.

| Tool | Input | Returns | Used for |
|---|---|---|---|
| `inspect_dimensions` | STL or FCStd path | Bounding box (min, max, size), volume, surface area | Overall size; "unchanged" checks against a reference |
| `inspect_solid` | STL path | Watertight?, number of bodies, any non-manifold edges | Printability: a watertight single solid |
| `measure_gap` | Two mesh paths (each with an optional placement) | Minimum distance, or overlap volume if they intersect, plus where it occurs | Clearances, interference, seating |
| `render_views` | Mesh path(s), list of views | PNG paths: iso, front, top, bottom, ... | Visual review of the parts and the assembly |
| `render_section` | Mesh path(s), a plane (point + normal) | PNG path of the cross-section | Seeing interfaces, holes and walls inside the part |
| `read_parameters` | FCStd path | Spreadsheet parameters (name, value, description) and features (label, type, description) | Reading the design intent |
| `overhang_report` | STL path, build direction, angle limit | Area above the overhang limit, and where it is | Printing without supports |

New tools are added only when the judge reports a check as UNTESTED for lack of one (D23).

## Runtime (planned)

- **Docker image:** Ubuntu with FreeCAD from Ubuntu's own packages, run headless with `freecadcmd`, plus Python with `trimesh` and the MCP server. Built for arm64, since the host is an Apple Silicon Mac. Docker Desktop must be running.
- **Connection:** registered in the repo's `.mcp.json` as a stdio server, launched with `docker run -i --rm -v <repo>:/work <image>`.
- **The same image runs FreeCAD for builds**, so the builder and the judge use the same FreeCAD version. How the builder calls it will go in `knowledge/tools/freecad.md`.

## Security

- The server only reads files under the mounted repo, and only writes images to a folder for its outputs.
- Each tool does one fixed thing. No tool accepts code or arbitrary expressions to run.
- Louis reviews every tool before it's used.
