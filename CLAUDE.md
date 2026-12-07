# Agentic CAD

These are instructions for Claude Code sessions that **build the tooling** in this repo.

- Read `README.md` (the vision, principles and workflow) and `docs/decisions.md` (every decision, with its reason) before changing anything.
- If a decision changes, update `docs/decisions.md` and `README.md`.

Build agents can see this file (hypothesis H4 in `docs/decisions.md`). So keep it to process. Design advice and conventions belong in `knowledge/`.

## Working with Louis

- **Go step by step.** Louis reviews every change, so make small changes one at a time. Don't make one big change.
- **No conda or mamba** on the host. Tooling runs in Docker, which needs Docker Desktop running. Keep the setup simple.
- **Git:** this is a local repo. Commit only when asked, or as part of `/cad-note` and `/cad-spec` sign-off. Louis handles the remote and all pushing.
  - Commit messages use Conventional Commits with the standard types only. The domain goes in the scope: `knowledge`, `spec`, `run`, `eval`, `inspect`, `skills`, `agents`, `template`, `docker`, `repo`.
  - One kind of change per commit. The `commit-msg` hook in `.githooks/` enforces both (D33).
- **Capturing knowledge:** when Louis explains an engineering principle, a printing problem or a tool quirk, offer to save it with `/cad-note`.
- **Notion:** the project page is Projects / Agentic CAD Designer. It holds the experiment pages (the Jobo 1540 roller extender is the first) and a Logs database for session logs.
