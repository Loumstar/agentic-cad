#!/bin/sh
# Keep design data out of mixed commits (docs/decisions.md D33):
#   - a commit scoped knowledge/spec/run/eval may only change that scope's paths;
#   - those paths may only change in a commit with the matching scope.
# Harness and docs commits are not restricted further.

header=$(head -n 1 "$1")
case "$header" in Merge*|Revert*|fixup!*|squash!*|amend!*) exit 0 ;; esac

# Scope from "type(scope): subject" or "type(scope)!: subject"; empty if unscoped.
scope=$(printf '%s\n' "$header" | sed -n 's/^[a-z]*(\([^)]*\))!\{0,1\}:.*/\1/p')

# Design-data scope that owns a path, or nothing for harness/docs paths.
owner() {
  case "$1" in
    experiments/_template/*) ;;
    knowledge/*) echo knowledge ;;
    experiments/*/runs/*/eval/*) echo eval ;;
    experiments/*/runs/*) echo run ;;
    experiments/*/spec.md | experiments/*/reference/*) echo spec ;;
  esac
}

case "$scope" in knowledge | spec | run | eval) data_scope=$scope ;; *) data_scope= ;; esac

errors=$(git diff --cached --name-only | while IFS= read -r path; do
  o=$(owner "$path")
  if [ -n "$data_scope" ] && [ "$o" != "$data_scope" ]; then
    echo "  $path is not part of ($data_scope)"
  elif [ -z "$data_scope" ] && [ -n "$o" ]; then
    echo "  $path can only change in a ($o) commit"
  fi
done)

if [ -n "$errors" ]; then
  echo "✖ scope/path check failed for: $header"
  echo "$errors"
  echo "Split the commit so design data (knowledge, spec, run, eval) is committed on its own."
  exit 1
fi
