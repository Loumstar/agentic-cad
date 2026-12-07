// Conventional Commits with the standard types only; the domain goes in the scope.
// See docs/decisions.md D33. Path ownership is checked separately by .githooks/check-scope-paths.sh.
export default {
  extends: ["@commitlint/config-conventional"],
  rules: {
    "scope-enum": [
      2,
      "always",
      [
        // design data and results
        "knowledge",
        "spec",
        "run",
        "eval",
        // harness
        "inspect",
        "skills",
        "agents",
        "template",
        "docker",
        // repo setup and tooling
        "repo",
      ],
    ],
  },
};
