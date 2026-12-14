# Contributing

Start with the [House of AI Gatekeeper and participation guide](GOVERNANCE.md). Propose public work in Issues or submit a pull request from a fork. Use the [security guidance](SECURITY.md) for sensitive concerns.

For each replayable result, describe the exact claim, regeneration command, expected output, input provenance and scope. Include a confirming test and, where possible, a mutation that must be rejected. Do not turn a finite-pool bound into a global statement or silently replace a published attribution.

Use the standard-library offline test suite. A separate reviewer should rerun the command from a clean checkout before an evidence-bearing release. Keep author-provided input files out of the repository unless their redistribution is cleared. Use repository issues for public, non-sensitive reproducibility reports. Request private review instead of filing confidential information publicly.
