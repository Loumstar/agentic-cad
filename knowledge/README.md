# Knowledge base

These notes steer design decisions. Both the builder (`/cad-build`) and the judge (`/cad-eval`) read them, so they share the same knowledge while reasoning independently.

**What notes are for.** Think of them as commits on top of the model's own engineering knowledge: small pushes in the right direction, not a rulebook that covers everything. Agents still reason from general engineering knowledge, and notes correct or sharpen that reasoning where it goes wrong or where Louis has a preference.

Read all of it before designing or judging. It's kept small and flat on purpose, so it can be read in one pass.

## Files

| File | What goes in it |
|---|---|
| `conventions.md` | Project conventions: units, coordinate frames, output files, naming and labelling |
| `engineering.md` | Design principles: assembly and disassembly, serviceability, strength, load paths, fasteners, ergonomics |
| `printing.md` | 3D-printing (FDM) rules: clearances, offsets, overhangs, bridging, orientation, walls, materials, printer-specific values |
| `tools/<tool>.md` | Quirks and working recipes for a CAD tool (`freecad.md`, ...) |

Add a topic file when a note doesn't fit any of these, and add it to this table too. Split a file into a folder only once it's too long to read comfortably. Printer-specific values may move to `printers/<printer>.md` once there are enough of them.

## Note format

```
### <Rule as a short imperative>
- Why: <the reason, or the failure it prevents>
- Apply: <when and how it applies, with numbers if there are any>
- Source: Louis | experiment <name> (<YYYY-MM-DD>) | general knowledge
- Status: confirmed | unverified
```

## What makes a note useful

An agent must be able to act on a note without asking anything. A note that only names a problem is not useful. For example, "prints over- and under-extrude, so offset mating faces" gives no direction, no amount and no scope. A useful note says:

- **What to do**: the concrete modelling action, e.g. "offset each mating face outward by X".
- **How much**: numbers, or a rule for choosing them. Say which convention a number uses: per face or per side, radial or diametral.
- **When it applies**: which features or fits, and when it doesn't apply.
- **What it depends on**: whether the number changes with the printer, material, nozzle or orientation, and which ones it was measured on.

If a lesson can't be made specific yet, it isn't ready to be a note. Record it as a hypothesis in `docs/decisions.md` instead.

## Status

- **confirmed** means Louis stated or approved it, or a real print or test proved it.
- **unverified** means it's plausible but not yet checked. Use it, but say so when you rely on it.

## Changing knowledge

Every change goes through `/cad-note`:
1. Check the change for conflicts with the existing notes.
2. Check it for conflicts with every signed-off `experiments/*/spec.md`.
3. Write the note.
4. Commit it locally, one commit per change.

Any spec the change affects is then re-checked with `/cad-spec revalidate`.

One rule per note. If a new note overlaps an existing one, update the existing note instead of adding another.
