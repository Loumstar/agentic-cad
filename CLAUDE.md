# Agentic CAD

Louis's testbed for learning how to use agents at scale for CAD. The project is highly experimental: we're finding out what works, and the layout will change.

**Vision:**
- Louis describes a problem in a short spec session (talk, upload files, give dimensions, discuss solutions).
- Agents then build and judge the design without him, in parallel, and eventually as jobs on his home OS or in the cloud.

**The test for everything here:** *does this speed up Louis's CAD design while still following good engineering principles?* Roughly 10 minutes of spec is the aim. A build taking 30 minutes or less is fine.

This file is for sessions that **build the tooling**. The rationale and the history behind each decision are in `docs/decisions.md`, and they are the source of truth. When a decision changes, update both files.

## Principles

1. **The spec carries everything.** If a builder needs something, it belongs in the spec. There are no side channels: nobody steps in during a build. A build that goes wrong teaches us what the spec or the knowledge was missing.
2. **Settle the function, leave the details.**
   - Functional requirements and ranked optimisation goals are settled with Louis before sign-off.
   - Numbers that matter are written in the spec and never assumed.
   - Anything the spec leaves out is the builder's decision.
3. **Knowledge steers the model; it doesn't program it.** `knowledge/` notes are like commits on top of the model's own engineering knowledge: small pushes in the right direction. Builders reason from general engineering knowledge as well as the notes. Every number a builder picks needs a reason behind it. When there's no principle to go on, it still finishes, and flags the decision.
4. **Builds are fresh, isolated black boxes.**
   - Every build starts from the spec, with nothing carried over from an earlier session.
   - Inside its session, the builder can do anything: write analysis code, re-read the spec, correct its own mistakes.
   - Nothing from outside the spec and `knowledge/` reaches it.
   - A promising earlier design is carried forward only by naming it in a new spec version. The builder then creates a new file guided by it, and never edits it.
5. **The judge reasons before it scores, and sees designs, not thinking.**
   - It compares the spec with the design, gives its verdict, and only then scores the builder's own verdicts.
   - It reviews designs through the parametric file, the STL and images. It never reviews through code, and never sees the builder's code, notes or flags.
   - It's expected to catch over-engineered or overly complex designs.
6. **Flagged decisions go to a human.** Assumed, unclear or unguided decisions, and gaps in the spec, are for Louis to resolve. The judge doesn't rule on them.
7. **Less code over time.** The goal is MCP tools rich enough that agents don't need to write code, for capability and for security and control. The builder may write code for now. The judge already works only through tools.
8. **Experiment with single variables.** Change one thing at a time (the spec, the knowledge, a tool) and rebuild fresh. Builds vary from run to run, so run several builds before trusting a conclusion.

## Agents and what they see

| | `/cad-spec` (interactive, with Louis) | `/cad-build` (black box) | `/cad-eval` (judge, separate agent) |
|---|---|---|---|
| **Reads** | Notion, Louis's files, `knowledge/` | The spec, `knowledge/`, `experiments/<name>/reference/` | The spec, `knowledge/`, the run's `out/` through `cad-inspect` |
| **Never reads** | (none) | Other runs; no input from Louis during the build | The builder's `work/`, `notes.md` and `flags.md`; `verdicts.md` only after its own verdict |
| **Can do** | Settle function and goals; propose solutions; leave non-functional details out | Anything inside its session | Call `cad-inspect` tools, read files, view images. No shell |
| **Writes** | `spec.md`, committed when signed off | The run folder (see layout below) | `eval/report.md` |

Louis may talk to the judge **only to enable tools** it reports missing, then re-run it fresh. He never talks to it about its opinion.

## The loop

1. `/cad-spec`: Louis and the agent agree a spec, and it's committed.
2. `/cad-build`: a fresh, isolated build.
3. `/cad-eval`: a fresh, isolated judge.
4. Louis reads the judge's report and the builder's `flags.md`. He resolves each flag in one of three ways:
   - A **new spec version**, which may name a promising design as the one to follow. Rebuild after it.
   - A **new note** with `/cad-note`. The note is checked for conflicts with other notes and with signed-off specs, then committed. Re-check any spec it affects with `/cad-spec revalidate`.
   - **Accept as is.**

## Repository layout

```
CLAUDE.md                     # this file: context for building the tooling
docs/decisions.md             # every agreed decision, with the reason; plus hypotheses and deferred work
knowledge/                    # notes shared by builder and judge (format: knowledge/README.md)
  conventions.md  engineering.md  printing.md  tools/freecad.md
tools/cad-inspect/            # the judge's measuring tools (MCP server, runs in Docker): README.md is the design
docker/                       # the shared image: headless FreeCAD + trimesh + cad-inspect (build order step 3)
.githooks/commit-msg          # commitlint + scope/path check (D33)
package.json, commitlint.config.mjs
.claude/skills/               # cad-spec, cad-build, cad-eval, cad-note
.claude/agents/cad-evaluator.md
experiments/
  _template/spec.md
  <name>/
    spec.md                   # versioned in git; each signed-off version is a commit
    reference/                # input files, and any earlier designs a spec version names
    runs/<YYYY-MM-DD>-<solution>[-n]/
      meta.md                 # date, spec version + commit, knowledge commit, model
      out/                    # <part>.FCStd (parametric) + <part>.stl: the deliverables
      verdicts.md             # builder's own result for each check (judge reads it only after its verdict)
      flags.md                # assumed / unclear / unguided decisions, spec gaps, note candidates: for Louis
      notes.md                # builder's process notes: for Louis
      work/                   # builder's scratch code: for Louis, never the judge
      eval/report.md          # the judge's report
```

`experiments/rod_bracket/` comes from before this workflow (FreeCAD and Onshape notebooks), and it's kept for reference.

## Working with Louis on tooling

- **Go step by step.** Louis reviews every change, so make small changes one at a time. Don't make one big change.
- **No conda or mamba** on the host. Tooling runs in Docker, which needs Docker Desktop running. Keep the setup simple.
- **Git:** this is a local repo. Commit only when asked, or as part of `/cad-note` and `/cad-spec` sign-off. Louis handles the remote and all pushing.
  - Commit messages use Conventional Commits with the standard types only. The domain goes in the scope: `knowledge`, `spec`, `run`, `eval`, `inspect`, `skills`, `agents`, `template`, `docker`, `repo`.
  - One kind of change per commit. The `commit-msg` hook in `.githooks/` enforces both (D33).
  - In a fresh clone, run `npm install`, then `git config core.hooksPath .githooks`.
- **Capturing knowledge:** when Louis explains an engineering principle, a printing problem or a tool quirk, offer to save it with `/cad-note`. Design conventions such as units go in `knowledge/conventions.md`, not in this file.
- **Decisions:** when a decision is made or changed, record it in `docs/decisions.md`, with its reason.
- **Notion:** the experiment pages live under Projects / Agentic CAD Designer / Experiments. The Jobo 1540 roller extender is the first problem.
