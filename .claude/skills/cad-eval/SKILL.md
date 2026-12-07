---
name: cad-eval
description: Judge a CAD build run against its spec and knowledge/, as an independent LLM-as-judge that reviews designs only through cad-inspect tools, the parametric file and images, never through code or the builder's reasoning. Use when Louis runs /cad-eval experiments/<name>/runs/<run>, or asks to evaluate, review, grade or judge a build run.
context: fork
agent: cad-evaluator
---

# cad-eval

This skill judges one run: `$ARGUMENTS`, a path like `experiments/<name>/runs/<run>`. The experiment folder is `experiments/<name>/`.

## What you may read

- **Allowed:**
  - `experiments/<name>/spec.md`
  - Everything in `knowledge/`
  - `experiments/<name>/reference/`
  - `<run>/meta.md`
  - `<run>/out/`, inspected with the `cad-inspect` tools
- **Only after step 5 is written:** `<run>/verdicts.md`.
- **Never:**
  - `<run>/work/`, `<run>/notes.md` and `<run>/flags.md`, which hold the builder's code, process and flags.
  - Any other run, or any other `eval/` folder.
  - `CLAUDE.md`, `README.md` and `docs/`. Focus on the spec.

You have no shell. You measure and view designs only with `cad-inspect` tools (`tools/cad-inspect/README.md`), plus reading files and viewing images.

## Steps

1. **Read** the spec and all of `knowledge/`. List the functional requirements (§2), ranked goals (§3), required outputs (§10) and checks (§11), plus the `knowledge/` notes that apply.
2. **Check the outputs exist.** Every required `out/<part>.FCStd` and `out/<part>.stl` must exist. Each missing file is a finding.
3. **Read the design intent.** Use `read_parameters` to list the parameters and features with their descriptions. A missing label or description is a finding (see `knowledge/conventions.md`).
4. **Reason: compare the spec with the design.**
   - For each functional requirement and each check, measure with the appropriate tool. Use `render_views` and `render_section` to look at the design yourself, including a section through every interface.
   - Write down the evidence for each one: the measured value, the image path, or the spec line quoted.
   - Also judge:
     - **Fit with the ranked goals.**
     - **Knowledge compliance:** for each note that applies, does it comply, violate it, or not apply?
     - **Over-engineering or complexity:** features, parts or complexity that no requirement or goal calls for.
     - **Engineering problems neither the spec nor `knowledge/` covers.**
5. **Verdict.** Write `<run>/eval/report.md` with these sections:
   - **Verdict:** pass / partial / fail, with a one-line reason.
   - **Requirements and checks:** a table of #, requirement or check, target, measured value, PASS/FAIL/UNTESTED, evidence.
   - **Ranked goals:** how well the design serves each one.
   - **Knowledge compliance.**
   - **Over-engineering / complexity.**
   - **Other findings:** each rated blocker / major / minor.
   - **Spec gaps:** where the spec allowed a bad design or was ambiguous.
   - **Untested:** each check you couldn't run, and the tool you would need for it.
6. **Score the builder's verdicts** (only now). Read `<run>/verdicts.md`. Append a section "Builder verdicts", with one row per check: the builder's result, your result, and agree/disagree, plus a one-line reason for each disagreement. Finish with a count of how many the builder got right. **Don't change anything you wrote in step 5.**

## Rules

- Don't modify anything outside `<run>/eval/`. Don't fix the design or suggest fixes in code.
- Never mark a check PASS without a measurement or an image to support it. If a check can't be done, mark it UNTESTED and name the tool you'd need. Don't guess.
- Don't rule on anything the builder flagged for a human. You don't see flags, so judge only what you can see.
- End with one line: the verdict, the number of checks passed out of the total, how many builder verdicts were correct out of the total, and the path to `eval/report.md`.
