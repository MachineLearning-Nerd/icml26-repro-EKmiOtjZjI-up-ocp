# Machine-readable outputs

The JSON files in this directory are the recorded outputs of the local audit. They remain useful for inspection even though the public checkout omits the ignored `upstream/` dependency.

- `axp_audit.json`: literal/source-adjusted UP and KT metrics on AXP;
- `pareto_audit.json`: 50 shared-alpha pairwise comparisons;
- `sinusoid_audit.json`: 100-stream synthetic protocol;
- `theorem_audit.json`: 500 theorem-bound audit cells and retained failures;
- `publication_gate.json`: authoritative release status;
- `local_gate.json`: compatibility copy of the same evidence-local gate.

`VERIFIED_SCOPED` means the recorded contract passed. `FALSIFIED_SCOPED` means an executable counterexample violates the literal statement. `BLOCKED_MISSING_UPSTREAM` means the current public clone lacks the pinned data/source bundle required to rerun the route.
