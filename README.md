# Agentic CAD

A testbed for learning how to use agents at scale for CAD. A person describes a problem in a short spec session, then agents build and judge the design on their own. Eventually this runs in parallel, as jobs on a home server or in the cloud.

**The test for everything here:** *does this speed up my CAD design while still following good engineering principles?* Roughly 10 minutes of spec is the aim, and a build taking 30 minutes or less is fine.

The project is highly experimental. We're finding out what makes a spec buildable, which CAD tools let agents work at scale, and how to evaluate agents' designs. Every decision, and the reason for it, is recorded in [`docs/decisions.md`](docs/decisions.md).

## Principles

1. **The spec carries everything.** If a builder needs something, it belongs in the spec. There are no side channels: nobody steps in during a build. A build that goes wrong teaches us what the spec or the knowledge was missing.
2. **Settle the function, leave the details.**
   - Functional requirements and ranked optimisation goals are settled before sign-off.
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
6. **Flagged decisions go to a human.** Assumed, unclear or unguided decisions, and gaps in the spec, are for a person to resolve. The judge doesn't rule on them.
7. **Less code over time.** The goal is MCP tools rich enough that agents don't need to write code, for capability and for security and control. The builder may write code for now. The judge already works only through tools.
8. **Experiment with single variables.** A run depends on three versioned inputs: the **spec**, the **knowledge** and the **harness** (skills, agents, tools, Docker image, spec template). Change one at a time and rebuild fresh. Builds vary from run to run, so run several before trusting a conclusion.

## How it works

| | `/cad-spec` (interactive) | `/cad-build` (black box) | `/cad-eval` (judge, separate agent) |
|---|---|---|---|
| **Reads** | The conversation, uploaded files, Notion, `knowledge/` | The spec, `knowledge/`, `experiments/<name>/reference/` | The spec, `knowledge/`, the run's `out/` through `cad-inspect` |
| **Never reads** | (none) | Other runs; no input from a person during the build | The builder's `work/`, `notes.md` and `flags.md`; `verdicts.md` only after its own verdict |
| **Can do** | Settle function and goals; propose solutions; leave non-functional details out | Anything inside its session | Call `cad-inspect` tools, read files, view images. No shell |
| **Writes** | `spec.md`, committed when signed off | The run folder | `eval/report.md` |

A person may talk to the judge **only to enable tools** it reports missing, then re-run it fresh. They never talk to it about its opinion.

**The loop:**
1. `/cad-spec`: agree a spec, and commit it.
2. `/cad-build`: a fresh, isolated build.
3. `/cad-eval`: a fresh, isolated judge.
4. A person reads the judge's report and the builder's `flags.md`, and resolves each flag in one of three ways:
   - A **new spec version**, which may name a promising design as the one to follow. Rebuild after it.
   - A **new note** with `/cad-note`. The note is checked for conflicts with other notes and with signed-off specs, then committed. Re-check any spec it affects with `/cad-spec revalidate`.
   - **Accept as is.**

## Repository layout

```
README.md                     # this file
CLAUDE.md                     # short instructions for Claude Code sessions that build the tooling
docs/decisions.md             # every agreed decision, with the reason; plus hypotheses and deferred work
knowledge/                    # notes shared by builder and judge (format: knowledge/README.md)
  conventions.md  engineering.md  printing.md  tools/freecad.md
tools/cad-inspect/            # the judge's measuring tools (MCP server, runs in Docker)
docker/                       # images named by contents: freecad.Dockerfile (CAD runtime), inspect.Dockerfile (+ cad-inspect)
.claude/skills/               # cad-spec, cad-build, cad-eval, cad-note
.claude/agents/cad-evaluator.md
.githooks/                    # commitlint + scope/path check
experiments/
  _template/spec.md
  <name>/
    spec.md                   # versioned in git; each signed-off version is a commit
    reference/                # input files, and any earlier designs a spec version names
    runs/<YYYY-MM-DD>-<solution>[-n]/
      meta.md                 # date, solution, spec / knowledge / harness commits, model
      out/                    # <part>.FCStd (parametric) + <part>.stl: the deliverables
      verdicts.md             # builder's own result for each check
      flags.md                # assumed / unclear / unguided decisions, spec gaps, note candidates
      notes.md, work/         # builder's process notes and scratch code (never shown to the judge)
      eval/report.md          # the judge's report
```

`experiments/rod_bracket/` comes from before this workflow (FreeCAD and Onshape notebooks), and it's kept for reference.

## Setup

- **Claude Code.** The skills and the judge agent live in `.claude/`.
- **Commit hooks.** Run `npm install`, then `git config core.hooksPath .githooks`. Commits use Conventional Commits with the standard types, and the domain goes in the scope (`knowledge`, `spec`, `run`, `eval`, `inspect`, `skills`, `agents`, `template`, `docker`, `repo`). The hook keeps design data out of mixed commits (decision D33).
- **Docker Desktop.** FreeCAD and `cad-inspect` run in Docker. Nothing conda-related is installed on the host. Build the CAD runtime with `docker build -f docker/freecad.Dockerfile -t agentic-cad/freecad docker`.

## Status

Built so far: the workflow, the skills, the knowledge base structure, the commit conventions and the FreeCAD image. `cad-inspect` has one placeholder tool. Next up: the first real spec (a Jobo 1540 roller extender), built and judged end to end. The judge then asks for the inspection tools it needs, and we build them as it asks (D36). The full build order is in `docs/decisions.md`.
