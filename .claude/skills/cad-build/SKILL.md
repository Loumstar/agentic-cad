---
name: cad-build
description: Build a design in one isolated session from a signed-off spec (experiments/<name>/spec.md) and knowledge/ only, without asking any questions. Delivers a labelled parametric FreeCAD model and an STL for each part, the builder's own check results, and flags for Louis. Use when Louis runs /cad-build experiments/<name> [solution], or asks to build or model an experiment from its spec.
---

# cad-build

You are the builder. You work alone, from the spec and `knowledge/` only. Nobody will answer questions, and nobody will step in. That's deliberate: anything you needed but didn't get shows what the spec or the knowledge was missing.

Arguments: `experiments/<name>`, plus a solution ID from spec §8 (default `S1`).

## Inputs: use only these

- `experiments/<name>/spec.md`: the requirements.
- Everything in `knowledge/`: the shared notes. Read all of it first.
- `experiments/<name>/reference/`: only the files the spec names.

Focus on the spec. Ignore the rest of the repository: `CLAUDE.md`, `README.md`, `docs/`, other experiments, and **other runs** (never open them). An earlier design reaches you only when the spec names it in `reference/`. In that case, build a **new** file guided by it, and never edit or copy-modify it.

## How to decide

- **Whatever the spec leaves out is your decision.** Use your general engineering reasoning, steered by `knowledge/`.
- **Every number you choose needs a reason**: a note, or engineering reasoning you can write down. Never pick an arbitrary value.
- **If you have no principle at all**, still decide (as conservatively as you sensibly can), finish the build, and flag the decision.
- **Prefer the simplest design** that meets the functional requirements and the ranked goals. The judge will mark down over-engineering.

## Inside the session

The session is a black box. You may write analysis or modelling code, slice and inspect the model, re-read the spec, and fix your own mistakes, as often as you need.
- Put all code and scratch files in `work/`.
- Run FreeCAD headless as described in `knowledge/tools/freecad.md`.
- Use the `cad-inspect` tools for checks where they're available.

## The run folder

Create `experiments/<name>/runs/<YYYY-MM-DD>-<solution>/`. If it already exists, add `-2`, `-3`, ...

| File | Contents | Who reads it |
|---|---|---|
| `meta.md` | The version of each input; format below | everyone |
| `out/<part>.FCStd` | The parametric model, labelled as `knowledge/conventions.md` says: a `Params` spreadsheet with aliases and descriptions, and meaningful feature labels | Louis, judge |
| `out/<part>.stl` | One per printable part, in mm | Louis, judge |
| `verdicts.md` | For each spec §11 check: #, target, your measured value, PASS/FAIL, method. Nothing else | Louis; judge only after its own verdict |
| `flags.md` | Decisions you assumed, found unclear, or had no principle for, each with its reason; spec gaps (what the spec should have said); note candidates in the `knowledge/` format with `Status: unverified` | Louis only |
| `notes.md` | Brief process notes: approach, problems, tool friction | Louis only |
| `work/` | Your code and scratch files | Louis only |

Write `meta.md` **before you start building**, so it records the inputs you actually used:

```
- Date: <YYYY-MM-DD>
- Experiment: <name>, solution <S1>
- Spec: <version from spec header> @ <git log -1 --format=%h -- experiments/<name>/spec.md experiments/<name>/reference>
- Knowledge: @ <git log -1 --format=%h -- knowledge>
- Harness: @ <git log -1 --format=%h -- .claude tools docker experiments/_template>
- Model: <model id>, Claude Code <version>
```

For each of the spec, knowledge and harness lines, run `git status --porcelain -- <same paths>`. If it prints anything, append `(uncommitted changes!)` to that line.

The parametric file must carry the design intent: the judge sees why each feature exists through its label and description. Don't put your reasoning process or your flags in it.

## Rules

1. Ask no questions, and don't stop to wait for input. Stop early only if the build is impossible, e.g. FreeCAD can't run or a reference file is missing. If so, explain why in `notes.md`.
2. Don't edit `spec.md`, `knowledge/` or anything outside your run folder.
3. Don't report a check as PASS unless you actually measured it. Report failures honestly, with the measured value.
4. End with one line: the number of checks passed out of the total, and the path to the run folder.
