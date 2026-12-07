import pytest
import trimesh
from mcp.server.mcpserver.exceptions import ToolError

from cad_inspect import server


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A throwaway repo root holding a 40 x 20 x 5 mm box, a box with a missing face, and two boxes."""
    monkeypatch.setattr(server, "REPO", tmp_path)
    box = trimesh.creation.box(extents=(40, 20, 5))
    box.export(tmp_path / "box.stl")

    open_box = box.copy()
    open_box.update_faces(open_box.face_normals[:, 2] < 0.9)  # drop the top face
    open_box.export(tmp_path / "open_box.stl")

    other = trimesh.creation.box(extents=(10, 10, 10))
    other.apply_translation((100, 0, 0))
    trimesh.util.concatenate([box, other]).export(tmp_path / "two_boxes.stl")

    (tmp_path / "notes.txt").write_text("not a mesh")
    return tmp_path


def test_box_dimensions(repo):
    r = server.inspect_dimensions("box.stl")
    assert r["size"] == [40, 20, 5]
    assert r["min"] == [-20, -10, -2.5]
    assert r["volume_mm3"] == pytest.approx(4000)
    assert r["surface_area_mm2"] == pytest.approx(2 * (40 * 20 + 40 * 5 + 20 * 5))
    assert r["bodies"] == 1


def test_open_mesh_has_no_volume(repo):
    r = server.inspect_dimensions("open_box.stl")
    assert r["size"] == [40, 20, 5]
    assert r["volume_mm3"] is None


def test_counts_separate_bodies(repo):
    assert server.inspect_dimensions("two_boxes.stl")["bodies"] == 2


@pytest.mark.parametrize("path, message", [
    ("../outside.stl", "outside the repository"),
    ("/etc/passwd", "outside the repository"),
    ("notes.txt", "expected one of"),
    ("missing.stl", "does not exist"),
])
def test_refuses_bad_paths(repo, path, message):
    with pytest.raises(ToolError, match=message):
        server.inspect_dimensions(path)


def test_fcstd_counts_only_top_level_solids(repo):
    """A box with a hole cut out: only the cut result counts, not the box and cylinder it consumed.
    Needs FreeCAD, so it runs in the Docker image and is skipped on a plain host."""
    FreeCAD = pytest.importorskip("FreeCAD")
    doc = FreeCAD.newDocument("T")
    box = doc.addObject("Part::Box", "Box")
    box.Length, box.Width, box.Height = 40, 20, 5
    hole = doc.addObject("Part::Cylinder", "Hole")
    hole.Radius, hole.Height = 3, 10
    hole.Placement.Base = FreeCAD.Vector(20, 10, -1)
    cut = doc.addObject("Part::Cut", "Cut")
    cut.Base, cut.Tool = box, hole
    doc.recompute()
    doc.saveAs(str(repo / "part.FCStd"))
    FreeCAD.closeDocument("T")

    r = server.inspect_dimensions("part.FCStd")
    assert r["size"] == [40, 20, 5]
    assert r["bodies"] == 1
    assert r["volume_mm3"] == pytest.approx(4000 - 3.141592653589793 * 9 * 5, rel=1e-6)
