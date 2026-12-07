# CAD runtime: headless FreeCAD + trimesh (docs/decisions.md D29).
# Build:  docker build -f docker/freecad.Dockerfile -t agentic-cad/freecad docker
# Debian trixie is the base because it packages FreeCAD 1.0 for arm64; Ubuntu 24.04 has no arm64 build.
FROM debian:trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends freecad-python3 python3-numpy python3-pip \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --break-system-packages trimesh==5.2.2

# Let plain python3 import FreeCAD (not just freecadcmd); no display is available.
ENV PYTHONPATH=/usr/lib/freecad-python3/lib \
    QT_QPA_PLATFORM=offscreen

WORKDIR /work
