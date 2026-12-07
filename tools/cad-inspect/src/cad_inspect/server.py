"""cad-inspect: fixed, read-only measuring tools for CAD outputs, served over MCP (stdio).

Runs in the agentic-cad/inspect image with the repo mounted at /work. Each tool does one fixed
thing and never runs code it is given (see README.md, docs/decisions.md D16 and D22).
For local testing, CAD_INSPECT_ROOT points it at another directory.
"""

import os
from pathlib import Path
from typing import Any

import numpy as np
import trimesh
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

REPO = Path(os.environ.get("CAD_INSPECT_ROOT", "/work")).resolve()
MESH_SUFFIXES = {".stl", ".obj", ".ply", ".3mf"}

server = MCPServer(
    name="cad-inspect",
    instructions="Read-only measurements of CAD outputs. Paths are relative to the repo root. Lengths in mm.",
)


def resolve(path: str, suffixes: set[str]) -> Path:
    """Resolve a repo-relative path, refusing anything outside the repo or of the wrong type."""
    p = (REPO / path).resolve()
    if not p.is_relative_to(REPO):
        raise ToolError(f"{path} is outside the repository")
    if p.suffix.lower() not in suffixes:
        raise ToolError(f"{path}: expected one of {sorted(suffixes)}")
    if not p.is_file():
        raise ToolError(f"{path} does not exist")
    return p


def count_bodies(mesh: trimesh.Trimesh) -> int:
    """Groups of connected faces. Counted without repairing the mesh: the tools are read-only,
    and trimesh's split() would try to fill holes in open meshes (which needs networkx)."""
    faces = np.arange(len(mesh.faces))
    return len(trimesh.graph.connected_components(mesh.face_adjacency, nodes=faces, engine="scipy"))


def rounded(values) -> list[float]:
    return [round(float(v), 4) for v in values]


def fcstd_bounds(p: Path) -> dict[str, Any]:
    """Bounds and volume of the top-level solids in a FreeCAD document (objects nothing else consumes)."""
    import FreeCAD  # imported lazily: only FCStd inputs need it

    doc = FreeCAD.openDocument(str(p))
    try:
        shapes = [o.Shape for o in doc.Objects
                  if not o.InList and hasattr(o, "Shape") and o.Shape.Solids]
        if not shapes:
            raise ToolError(f"{p.name} has no top-level solids")
        bb = shapes[0].BoundBox
        for s in shapes[1:]:
            bb.add(s.BoundBox)
        return {
            "min": rounded((bb.XMin, bb.YMin, bb.ZMin)),
            "max": rounded((bb.XMax, bb.YMax, bb.ZMax)),
            "size": rounded((bb.XLength, bb.YLength, bb.ZLength)),
            "volume_mm3": round(sum(s.Volume for s in shapes), 4),
            "surface_area_mm2": round(sum(s.Area for s in shapes), 4),
            "bodies": len(shapes),
        }
    finally:
        FreeCAD.closeDocument(doc.Name)


@server.tool()
def inspect_dimensions(path: str) -> dict[str, Any]:
    """Bounding box (min, max, size along X/Y/Z), volume and surface area of a mesh (STL, OBJ, PLY, 3MF)
    or of the top-level solids in a FreeCAD file (FCStd). Volume is null for a mesh that is not watertight,
    because it is not meaningful there."""
    p = resolve(path, MESH_SUFFIXES | {".fcstd"})
    if p.suffix.lower() == ".fcstd":
        return {"path": path, **fcstd_bounds(p)}

    mesh = trimesh.load(p, force="mesh")
    lo, hi = mesh.bounds
    return {
        "path": path,
        "min": rounded(lo),
        "max": rounded(hi),
        "size": rounded(mesh.extents),
        "volume_mm3": round(float(mesh.volume), 4) if mesh.is_watertight else None,
        "surface_area_mm2": round(float(mesh.area), 4),
        "bodies": count_bodies(mesh),
    }


def main() -> None:
    server.run("stdio")


if __name__ == "__main__":
    main()
