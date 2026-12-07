# <Part name>: spec

<!--
/cad-spec writes this file and /cad-build reads it. The spec states the user's requirements only.
- Functional requirements and ranked goals are fully settled here.
- Numbers that matter are written here and never assumed.
- Anything left out is the builder's decision (it uses engineering reasoning and knowledge/).
- Never label anything "up to the builder". Just leave it out.
A builder with no conversation context must understand exactly what is required.
-->

- **Version:** v1 | v1.1 | v2 ...
- **Status:** draft | signed off (<YYYY-MM-DD>)
- **Source:** <Notion page URL, conversation, other references>
- **Type:** new design | modification of <reference>
- **Previous version:** <version and what changed, or "none">

## 1. Problem and use

What problem the part solves, where it lives, and how it's assembled, used and taken apart. Include the loads it carries, its environment, and anything it must never do.

## 2. Functional requirements

Each requirement is numbered and checkable.

| # | Requirement |
|---|---|
| FR1 | |

## 3. Goals, ranked

What to optimise for, in priority order. For example: 1. fit accuracy, 2. print without supports, 3. print time.

## 4. Reference geometry and reference designs

Leave this section out if there are none. All files live in `reference/`.

| File | What it is | How to use it |
|---|---|---|
| `reference/<file>` | original part / earlier design named as "the design to go for" | keep unchanged except FRx / build a new file guided by it; never edit it |

## 5. Coordinate frame and datums

- Origin:
- +X / +Y / +Z (in terms of the real object):
- Datums that dimensions are measured from:

## 6. Dimensions that matter

Only numbers the user requires. **Source** is one of: measured (by the user), derived (calculated from other values in this table), or reference (taken from a reference file).

| Name | Value (mm) | Source | Notes |
|---|---|---|---|
| | | | |

## 7. Interfaces and fits

| Interface | Mating part | Intent (in the user's words) | Number, if the user gave one |
|---|---|---|---|
| | | e.g. "rotates freely, a bit tight" | e.g. 0.1–0.2 mm per side |

## 8. Solutions

One entry per solution concept. If there are several, each build is assigned one (S1, S2, ...). Give as much detail as the problem needs: a joint type, key features, and any dimensions the user fixed.

### S1: <name>
<description>

## 9. Process

- Material:
- Printer (and nozzle):
- Print orientation, if the user requires one:
- Supports: none allowed | allowed where <...>

## 10. Outputs

Parts, and their file names, following `knowledge/conventions.md`: `out/<part>.FCStd` + `out/<part>.stl`.

| Part | Quantity printed | Notes |
|---|---|---|
| | | |

## 11. Checks

The judge runs these with `cad-inspect` tools (`tools/cad-inspect/README.md`), and the builder reports its own result for each one.

| # | Checks requirement | Target | Method (cad-inspect tool, or visual) |
|---|---|---|---|
| C1 | FR1 | | |

## 12. Keep unchanged / out of scope

What the build must not change or do.

## 13. Changelog

| Version | Date | Change |
|---|---|---|
| v1 | | first signed-off version |
