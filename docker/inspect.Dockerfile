# cad-inspect MCP server on top of the FreeCAD runtime (docs/decisions.md D29).
# Build:  docker build -f docker/inspect.Dockerfile -t agentic-cad/inspect tools/cad-inspect
# Needs agentic-cad/freecad built first, so builder and judge share one FreeCAD version.
FROM agentic-cad/freecad

# Installs the package and its pinned dependencies from tools/cad-inspect/pyproject.toml.
COPY . /opt/cad-inspect
RUN pip install --no-cache-dir --break-system-packages --root-user-action=ignore /opt/cad-inspect

# Speaks MCP over stdio; run with the repo mounted read-only at /work.
ENTRYPOINT ["cad-inspect"]
