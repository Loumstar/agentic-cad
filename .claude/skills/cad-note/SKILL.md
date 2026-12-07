---
name: cad-note
description: Add or update an engineering principle, 3D-printing rule, convention or CAD-tool quirk in the repo's knowledge base (knowledge/). Checks it for conflicts with existing notes and signed-off specs, then commits it locally. Use when Louis runs /cad-note <text>, says to remember or note something about how to design, print or use a CAD tool, or approves a note candidate from a build or evaluation.
---

# cad-note

This skill turns what Louis says into one actionable note in `knowledge/`. It's checked for conflicts and committed. It should be one command with no fuss.

Notes are commits on top of the model's own engineering knowledge. They push it in the right direction; they aren't a rulebook (see `knowledge/README.md`).

## Steps

1. **Read** `knowledge/README.md` for the files, format, bar and status meanings, then read every topic file.
2. **Classify** the note into exactly one topic file:
   - `conventions.md`
   - `engineering.md`
   - `printing.md`
   - `tools/<tool>.md`

   If none fits, create a new file and add it to the README table.
3. **Check that it's actionable**, against the bar in "What makes a note useful": what to do, how much (including the convention, e.g. per face or per side), when it applies, and what it depends on (printer, material, nozzle, orientation).
   - If something is missing and can't be reasonably inferred, ask Louis 1–3 short questions.
   - Never write a vague version in the meantime.
   - If Louis doesn't know yet, offer to record it as a hypothesis in `docs/decisions.md` instead.
4. **Check for conflicts.**
   - **Against existing notes:** if a note already covers this, update it rather than duplicating it. If the new note contradicts one, quote both and ask Louis which wins.
   - **Against signed-off specs:** scan `experiments/*/spec.md` for anything that contradicts the new note. List each affected spec and section.
5. **Write** the note in the standard format. Keep Louis's meaning and numbers exactly. Remove the `<!-- No notes yet -->` placeholder once the file has a note.
   - A note Louis gives directly gets `Source: Louis`, `Status: confirmed`.
   - A note candidate approved from a run gets the experiment and date as its source.
6. **Commit** locally, staging only the knowledge files you changed. Use `feat(knowledge): <rule>` for a new note, or `fix(knowledge): <rule>` for a correction. The commit hook rejects a knowledge commit that touches anything else. If `docs/decisions.md` also changed, commit it separately with `docs: ...`. Never push.
7. **Report** in one short message:
   - The final entry and its file.
   - The commit hash.
   - Any specs affected, with the suggestion `/cad-spec revalidate experiments/<name>`.

## Rules

- One rule per note. If Louis gives several, write several notes, in one commit or several.
- Never invent numbers Louis didn't give.
- Don't edit anything outside `knowledge/`, except the README table, or `docs/decisions.md` when recording a hypothesis.
