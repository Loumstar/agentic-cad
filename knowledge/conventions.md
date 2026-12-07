# Conventions

These conventions apply to every spec, build and evaluation. The note format is in `README.md`.

### Use millimetres for every length
- Why: one unit removes a whole class of scaling mistakes between the spec, the CAD model and the STL.
- Apply: write every length in the spec, the parametric model and the reports in mm. STLs are exported in mm.
- Source: Louis
- Status: confirmed

### Deliver an STL and a parametric model for every printable part
- Why: the STL is what gets printed. The parametric model lets Louis make small changes, and lets the judge read the design intent.
- Apply: write `out/<part>.FCStd` and `out/<part>.stl` for each printable part, using the part names given in the spec. No STEP file. The deliverables are the same whichever CAD tool is used.
- Source: Louis
- Status: confirmed

### Name and describe every parameter and feature
- Why: as the knowledge grows, it gets hard to see why a feature or value exists. An unexplained 0.05 mm offset means nothing to a user or the judge.
- Apply:
  - Put the driving dimensions in a spreadsheet named `Params`. Each one gets an alias in `snake_case` (e.g. `roller_hole_d`) and a description saying what it is and why it has that value. The description cites the spec item or note, e.g. "free-turning fit, spec §7".
  - Give each feature a meaningful label, e.g. `RollerHole_Pocket`, never `Pocket001`.
- Source: Louis
- Status: confirmed

### State the coordinate frame and datums
- Why: a dimension is ambiguous unless everyone knows what it's measured from.
- Apply: every spec defines its origin, the meaning of +X/+Y/+Z in terms of the real object, and the datums its dimensions are measured from. The parametric model uses the same frame.
- Source: setup session (2026-12-06)
- Status: confirmed
