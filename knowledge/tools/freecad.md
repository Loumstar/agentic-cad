# FreeCAD

Quirks, gotchas and working recipes for driving FreeCAD headless. The note format is in `../README.md`.

### Run FreeCAD in the `agentic-cad/freecad` Docker image
- Why: FreeCAD isn't installed on the host. The image pins FreeCAD 1.0.0 and trimesh 5.2.2, so builds and inspection use the same versions.
- Apply:
  - Run from the repo root: `docker run --rm -v "$PWD":/work agentic-cad/freecad python3 <script path relative to repo root>`. The repo is mounted at `/work`, so read and write paths under `/work`.
  - `import FreeCAD, Part, Mesh, trimesh` works directly.
  - If the image is missing, build it: `docker build -f docker/freecad.Dockerfile -t agentic-cad/freecad docker`.
- Source: setup smoke test (2026-12-07)
- Status: confirmed

### Run scripts with `python3`, not `freecadcmd`
- Why: `freecadcmd` prints a progress bar for every recompute and save. That buries the script's own output, including check results.
- Apply: use `python3 script.py` in the image. Only fall back to `freecadcmd` if a module needs the FreeCAD application environment.
- Source: setup smoke test (2026-12-07)
- Status: confirmed

### Drive dimensions from the `Params` spreadsheet with expressions
- Why: this is how a model meets the labelling convention (`../conventions.md`) and stays editable. It works headless in FreeCAD 1.0.
- Apply:
  - Create the sheet: `params = doc.addObject("Spreadsheet::Sheet", "Params")`.
  - Each parameter is one row: `params.set("A1", "hole_d")`, `params.set("B1", "6.3 mm")`, `params.setAlias("B1", "hole_d")`, and the description in `C1`.
  - Bind a feature to it: `feature.setExpression("Radius", "Params.hole_d / 2")`, and set `feature.Label` to a meaningful name.
  - Call `doc.recompute()` after any parameter change, before saving or exporting.
- Source: setup smoke test (2026-12-07)
- Status: confirmed
