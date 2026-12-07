---
name: cad-spec
description: Work with Louis to turn a design problem (a conversation, uploaded files, a Notion page) into a signed-off, versioned engineering spec at experiments/<name>/spec.md that a fresh, isolated build agent can build from. Settles functional requirements and ranked goals, proposes solutions, and leaves non-functional details to the builder. Also revises a spec into a new version, or re-checks one after knowledge/ changes. Use when Louis runs /cad-spec [new|revise|revalidate] experiments/<name>, or asks to spec out, define or update a part for building.
---

# cad-spec

This is the interactive phase. Louis talks through the problem, uploads files, gives dimensions and discusses solutions. You turn that into `experiments/<name>/spec.md`, based on `experiments/_template/spec.md`.

The builder that reads the spec has no conversation context. If something isn't in the spec, it doesn't exist for the builder. The principles behind this are in `README.md`, and the decisions in `docs/decisions.md` (D5–D11).

## Modes

- **new** (the default): write a first spec.
- **revise**: make a new version, e.g. after a build or a review. This may name a promising earlier design as the one to go for: copy that file into `reference/` and describe it in spec §4.
- **revalidate**: after `knowledge/` changes, compare a signed-off spec with the current knowledge, and come back to Louis only where they conflict. If something changes, it becomes a new version.

## What to settle and what to leave out

- **Settle with Louis, completely:**
  - Functional requirements: what the part does, what it mates with, loads, environment, what it must never do.
  - The ranked optimisation goals.
  - Every number that matters.

  None of these may be assumed.
- **Leave out of the spec:** non-functional details, such as chamfers, fillets, sizes that don't affect an interface, and cosmetic choices. The builder decides these using engineering reasoning and `knowledge/`. Don't ask Louis about them. Don't write "up to the builder" either; just leave them out.
- **Fits:** record the intent in Louis's words ("rotates freely, a bit tight"), plus a number only if he gives one. If he doesn't mention a fit and it doesn't affect function, leave it out.
- **Solutions:** if Louis has a solution, write it down. If not, work through the problem with him until there are one or more workable solutions (§8). Give each one the level of detail the problem needs.

## Rules

1. **Recommend; don't just ask.** Read `knowledge/` first, and use general engineering reasoning. Propose concrete answers and solutions with numbers. Ask Louis only about function, goals, measurements only he can take, and anything costly to get wrong.
2. **Question in small batches** of 1–4. Put your recommended option first.
3. **Challenge conflicts.** If an answer conflicts with an earlier one, with `knowledge/` or with the reference geometry, quote both and make Louis choose.
4. **Make every check runnable.** Each check in §11 names a target and a method: a `cad-inspect` tool, or visual inspection for genuinely fuzzy criteria.
5. **Offer to save lessons.** If Louis explains a principle that would apply beyond this part, offer `/cad-note`. Don't let it live only in the spec.
6. **Don't write `spec.md` before sign-off.** Before then you may explore: read files, download reference files into `reference/`, and measure reference meshes with throwaway scripts in the scratchpad.

## Steps

1. **Gather.**
   - Fetch the source and its attachments into `reference/`.
   - Read `knowledge/` and the template.
   - For a modification, measure the reference and report what you found.
2. **Understand the problem.** Restate it, then settle §1–3 (problem, functional requirements, ranked goals) before any solution detail.
3. **Propose solutions** and settle the numbers that matter (§5–8).
4. **Settle the process, outputs and checks** (§9–11), and what stays unchanged (§12).
5. **Keep a decisions log** after each round: Decided / Open / Conflicts.
6. **Run the quality check before sign-off.** Could a builder who has never seen this conversation build the right part from this spec? In particular:
   - Is every functional requirement checkable?
   - Is every number that matters present, with its source?
   - Is the coordinate frame unambiguous?
   - Does every interface have an intent?
7. **Get sign-off.** Present the summary and ask for explicit sign-off.
8. **Write and commit.**
   - Write `spec.md`, setting the version, status, date and changelog.
   - Commit `spec.md` and `reference/` locally: `feat(spec): <name> v<N>, <one-line summary>`. Use `fix(spec)` for a correction.
   - Print the command to build it in a fresh session:
     ```
     claude "/cad-build experiments/<name> S1"
     ```
