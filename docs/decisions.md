# Decisions

These decisions were agreed between Louis and Claude in the setup sessions on 2026-12-06 and 2026-12-07. Each one has a reason. To change a decision, edit its entry (don't delete it), note the date, and update `README.md` (or `CLAUDE.md`, for working process) if it's affected.

## Purpose and scope

**D1. The project is an experimental testbed.** We're learning what works; the repo layout will change over the next few weeks. There are three areas to explore:
- How to write a spec that any agent can build from.
- Which tools let this scale.
- How to evaluate the results.

**D2. The long-term goal is design jobs run at scale.** A spec skill feeds build agents that run in the background and in parallel, eventually as jobs on Louis's home OS or in the cloud, possibly started through an MCP. A system with several parts would be split up, one agent per part.
*Why:* Louis has little time for CAD and isn't good at making models easy to redesign. Some jobs, such as turning a mesh of the house interior into printable CAD, are too large to do by hand. The meta-goal is for Louis to learn how to use agents effectively at scale, beyond Claude Code.

**D3. The success test.** *Does this speed up Louis's CAD design while still following good engineering principles?* Roughly 10 minutes of spec is the aim, and a build taking 30 minutes or less is fine. Cost doesn't matter at this stage, because exploring is the point.

**D4. Out of scope for now:**
- Simulation and optimisation (e.g. making a part as light as possible while keeping it strong).
- Recorded conversations with marketplace clients as spec input.
- Multi-part systems.
- Turning a mesh into CAD.
- Deploying to the cloud or the home OS.
- A *building* MCP.
- Running several solution variants and ranking them.
- Owning the harness, i.e. writing the agent loop with the Claude Agent SDK or the Messages API instead of configuring Claude Code. *Why it's worth doing later:* it would enforce isolation that currently depends on instructions (no `CLAUDE.md`, no other runs), it suits jobs on the home OS, and Louis wants to learn it. Specs, knowledge, skill text and the MCP tools all carry over.

## Spec (`/cad-spec`)

**D5. The spec carries everything.** If the builder needs something, it goes in the spec. Louis never steps in during a build.
*Why:* stepping in can contradict the spec's intent, and it hides information that should have been in the spec. Learning to write better specs is part of the goal.

**D6. Settle the function; leave the details.**
- Functional requirements and ranked optimisation goals (e.g. print quality vs strength) are settled with Louis before sign-off.
- Numbers that matter are written in the spec and never assumed.
- Non-functional details, such as chamfers, fillets and the size of components that don't affect an interface, aren't written in the spec. They're the builder's decision.
*Why:* asking Louis every question defeats the purpose. Unclear function, on the other hand, sends a build in the wrong direction.

**D7. The spec states requirements only.** It never labels anything "up to the builder". The `/cad-build` instructions say that whatever the spec leaves out is the builder's decision.

**D8. Fits are stated as intent.** For example "rotates freely, a bit tight", with a number only when Louis gives one. Whether it works to leave clearances to the builder is an open experiment (see H2).

**D9. Solutions.** If the user has a solution, they describe it. Otherwise the spec agent works through the problem until it has one or more working solutions. How much detail a solution needs depends on the problem. With several solutions, each builder is assigned one. Jobo starts with a single solution.

**D10. Spec versions are git commits.** Each signed-off version gets a version number (v1, v1.1, v2, ...) and its own commit. A new version can name a promising earlier design as "a good example of the design to go for". That design is copied into `reference/`, and the builder creates a **new** file guided by it, never editing the original. This flow is a first guess (see H3).

**D11. Knowledge stays live, and specs get re-checked.** A signed-off spec doesn't freeze the knowledge. When `knowledge/` changes, any spec it affects is re-checked (`/cad-spec revalidate`). If they conflict, the spec is updated in a new version.

## Build (`/cad-build`)

**D12. Every build is fresh.** There's no conversation with the builder and no building on an earlier session.
*Why:* a builder that changes what it has already made loses track of the goal and tends to overcomplicate the design.

**D13. The build session is a black box.** Inside its session the builder can do anything, using the spec and `knowledge/` only: write analysis code (e.g. to slice the model), re-read the spec, and fix its own mistakes. Over-engineered results are expected sometimes, and catching them is the judge's job.

**D14. Builders use general engineering reasoning.** `knowledge/` is a set of small pushes on top of the model's existing knowledge, not a programming language. Every number the builder picks needs a principle or written reasoning behind it, never an arbitrary value. If there's no principle at all, it still finishes and flags the decision.

**D15. Outputs are the same whatever the tool.** Each printable part gets an STL and a parametric model. Features and parameters are named and described so that a user or the judge can see why each one exists. No STEP file.
*Why:* as the knowledge grows, it gets hard to see why a feature exists (e.g. an unexplained 0.05 mm offset) unless it is labelled.

**D16. Code is never a deliverable.**
- The builder may write code for now (experimental). The long-term preference is none, by using MCP tools.
- Code stays in `work/`, for Louis only.
- The judge never sees code.
*Why:* to make the tools more capable, and for security and control. Code an agent writes can reach things it doesn't need. Louis will review any tool code.

**D17. A run's outputs, and who sees them:**

| File | Louis | Judge |
|---|---|---|
| `out/<part>.FCStd`, `out/<part>.stl` | ✓ | ✓ |
| `verdicts.md` (builder's result per check) | ✓ | ✓ only after its own verdict |
| `flags.md` (assumed/unclear/unguided decisions, spec gaps, note candidates) | ✓ | ✗ |
| `notes.md`, `work/` (process notes, code) | ✓ | ✗ |

**D18. Flagged decisions go to a human.** Louis resolves each flag as a new spec version, a new note, or accepted as is. The judge doesn't rule on flags.

**D19. The builder must not browse other runs**, and it's told to concentrate on the spec, not on the rest of the repo. `CLAUDE.md` being visible to the builder is accepted for now; whether it influences builds can be tested later (H4).

## Judge (`/cad-eval`)

**D20. The judge is an LLM-as-judge, using a larger model focused on reasoning** (Opus, high effort).
- It reasons first: it compares the spec with the design outputs.
- Then it gives its verdict on whether they match.
- Only then does it read the builder's `verdicts.md` and score whether those verdicts are correct.

**D21. The judge sees the spec, `knowledge/` and the design** (the parametric file, the STL and images). It never sees the builder's thinking, code, notes or flags.

**D22. The judge measures only through fixed tools.** It has no shell. It uses `cad-inspect`, an MCP server running in Docker, plus permission to read files and view images.

**D23. Louis may enable tools for the judge**, then re-run it fresh. He never influences its opinion. The judge reports any check it couldn't run as UNTESTED, along with the tool it would need.

## Knowledge (`/cad-note`)

**D24. `knowledge/` is repo markdown.** It will be distilled into Notion later. It started nearly empty.

**D25. Notes must be actionable.** A note says what to do, how much, when it applies, and what it depends on (printer, material, orientation). A vague note is not written down.
*Why:* the first seeded note ("prints over- and under-extrude, so offset mating faces") gave an agent nothing to act on.

**D26. Every knowledge change is checked for conflicts**, against the other notes and against signed-off specs, and then committed locally. This is a lightweight version of the RFC/TDR process Louis knows from work.

**D27. Conventions (units, frames, output naming, labelling) live in `knowledge/conventions.md`**, not in `CLAUDE.md`. The overlap with `engineering.md` will be worked out in practice.

## Tooling

**D28. Headless FreeCAD for now.** Fusion 360 is dropped for now because its API only runs inside the desktop app, so it can't run at scale.

**D29. Docker, not conda.** Tooling runs in Docker, and nothing conda-related goes on the host. Updated 2026-12-07:
- Each CAD backend gets its own image, **named by what's inside, not by who uses it**:
  - `docker/freecad.Dockerfile` (→ `agentic-cad/freecad`): Debian trixie, FreeCAD 1.0.0 and trimesh. Both the builder and the judge need it.
  - `docker/inspect.Dockerfile` (→ `agentic-cad/inspect`): builds on the FreeCAD image and adds the `cad-inspect` server, so the builder and the judge always share one FreeCAD version.
- A future backend experiment (e.g. build123d) gets its own `<backend>.Dockerfile`.
- *Why Debian:* Ubuntu 24.04 has no arm64 FreeCAD package, and 22.04 only has 0.19.
- Python tools (e.g. `tools/cad-inspect`) are **uv projects**, so they can be installed and tested on the host. The image installs them from their `pyproject.toml`, so the host and Docker share one dependency list. FreeCAD itself stays Docker-only.

**D30. Git is local.** Louis handles the remote and all pushing.

**D31. Work goes step by step.** Louis reviews every change.

## Versioning and comparing runs

**D32. A run's result depends on three versioned inputs**, plus the model and run-to-run randomness:
- **The spec:** `experiments/<name>/spec.md` and `reference/`.
- **The knowledge:** `knowledge/`.
- **The harness:** everything that controls *how* the agents work, whatever the problem. That's the skills, agent definitions, tools, the Docker image and the spec template (`.claude/`, `tools/`, `docker/`, `experiments/_template/`).

Claude Code itself is the underlying harness. Ours is configuration on top of it.

**D33. Commits use Conventional Commits with the standard types only**, checked by commitlint. The domain goes in the **scope**:

| Change | Example |
|---|---|
| Knowledge | `feat(knowledge): ...` (add a note) / `fix(knowledge): ...` (correct one) |
| Spec | `feat(spec): jobo v1, ...` / `fix(spec): jobo v1.1, ...` |
| Build run | `test(run): jobo S1 2026-12-08` |
| Judge report | `test(eval): jobo S1 2026-12-08` |
| Harness | `feat(inspect)`, `fix(skills)`, `refactor(agents)`, `feat(template)`, `build(docker)` |
| Repo setup | `chore(repo): ...` |
| Docs | `docs: ...` |

*Why:* no invented types, so anyone who knows commitlint can read the history. The scope separates the three inputs. A local hook fits because Louis is the only contributor. With a team, the same checks would move to pull requests with a CI check.

A hook also checks paths. Design data (`knowledge`, `spec`, `run`, `eval`) changes **only** in a commit with the matching scope, and such a commit changes nothing else. Harness and docs commits are free to touch other harness and docs paths. Changes that depend on each other become separate commits, one after the other.

**D34. Each run records the version of all three inputs** in `meta.md`: the spec, knowledge and harness commits, plus the model. It also flags any of them with uncommitted changes, because a hash doesn't describe uncommitted edits. Compare two runs fairly only if they differ in one input and have no uncommitted changes.

**D35. `README.md` and `CLAUDE.md` are split** (2026-12-07). The vision, principles and workflow live in `README.md`, for people reading the repo. `CLAUDE.md` is short, process-only instructions for tooling sessions.
*Why:* Claude Code loads `CLAUDE.md` into every session automatically, builders included, while a README is only read when an agent chooses to open it. So less reaches the builder unasked (H4), and the repo has a proper front page.

**D36. Inspection tools are built only when a judge asks for them** (2026-12-07). We don't guess tools in advance. The loop:
1. The judge runs on a real job with the tools that exist.
2. For every check it can't complete, it writes a **tool proposal** in `eval/tool-requests/`. A proposal is a spec for a *general* tool (any part, not this one), and may include draft code. The judge **never runs** that code.
3. Louis and Claude review each proposal, generalize it or merge it with existing tools, then implement it with tests.
4. The judge reruns fresh.

`inspect_dimensions` is the only tool built so far, and it serves as the placeholder.
*Why:* building tools on guesses wastes effort on tools nobody needs. Letting the judge write and run its own code would break D16/D22, and an agent focused on one part writes tools for that part. Reviewing each proposal is what makes the tools general. The loop is slow at first, but each tool is reused by every later part.

## Accepted risks

- **The judge's isolation is enforced only by instructions.** It has no shell, but nothing technically stops it opening files it shouldn't read. Proper enforcement means running it in a sandbox later.
- **The builder runs with a shell on Louis's machine.** Only instructions keep it out of other runs. The long-term no-code MCP (D16) is meant to close this.

## Hypotheses to test

- **H1. The offset principle.** Louis offsets mating faces by about 0.05 mm, and it's usually good. Before it can be a note, we need to know:
  - Is it per face or per side, and radial or diametral?
  - How does it change for snug, sliding, free-turning and press fits?
  - What's the value for each printer? Louis knows they differ (Ender 3 vs Bambu Lab P2S).
  - Do hole orientation, size and material change it?
- **H2.** Can the builder choose clearances well from fit intent plus `knowledge/`, or must they be numbers in the spec?
- **H3.** Does naming a promising earlier design in a new spec version lead to better builds?
- **H4.** Does `CLAUDE.md` or other repo content influence builds?
- **H5.** How many builds per spec version are needed before a change in pass rate means something?
- **Jobo:** the reference is an STL mesh. Does "parametric model" mean rebuilding the half parametrically from measurements, or something else? Settle this in its `/cad-spec` session.

## Build order (step by step, each reviewed by Louis)

1. Documentation and `git init`: done.
2. Commit conventions: commitlint and the path-check hook.
3. The FreeCAD image (`docker/freecad.Dockerfile`): done. The smoke test passed: a `Params` spreadsheet drives the labelled features, then the part is saved as FCStd, exported as STL, and checked with trimesh.
4. The `cad-inspect` MCP server (`docker/inspect.Dockerfile`) with one placeholder tool, `inspect_dimensions`, registered in `.mcp.json`: done.
5. The first real spec: Jobo 1540, through `/cad-spec`. (The separate smoke-test step was dropped: Jobo is the first end-to-end run.)
6. The first build: `/cad-build` on Jobo in a fresh session.
7. The first judgement: `/cad-eval` on that run, then the D36 tool loop until the judge can complete its review.
