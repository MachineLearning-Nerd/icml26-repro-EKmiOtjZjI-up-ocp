# Conclusion


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_2dc64f0e96a2", "created_at": "2026-07-21T04:04:55+00:00", "title": "Outcome"}
-->
## Outcome
Six substantive claim outcomes: C1/C4/C5/C6 verified; C2/C3 falsified by executable counterexamples.

## Scope & cost
| | This reproduction | Full replication |
|---|---|---|
| Scope | AXP full released score stream, 50-alpha sweep, 100 synthetic streams | Same released protocols |
| Hardware | CPU | CPU |
| Time | seconds to minutes | no accelerator needed |
| Cost | /usr/bin/bash | /usr/bin/bash |
| Outcome | four verified, two falsified | source discrepancy retained |


---
<!-- trackio-cell
{"type": "code", "id": "cell_a5f7f8332143", "created_at": "2026-07-21T04:05:06+00:00", "title": "Unit tests and local gate", "command": ["python", "-m", "unittest", "discover", "-s", "repro/tests", "-v"], "exit_code": 0, "duration_s": 4.548}
-->
````bash
$ python -m unittest discover -s repro/tests -v
````

exit 0 · 4.5s


````output
test_axp_table_level_literal_update (test_audits.UPOCPAuditTests.test_axp_table_level_literal_update) ... ok
test_pareto_and_sinusoid (test_audits.UPOCPAuditTests.test_pareto_and_sinusoid) ... ok
test_source_alpha_adjustment_is_material (test_audits.UPOCPAuditTests.test_source_alpha_adjustment_is_material) ... ok
test_theorem_counterexamples_are_retained (test_audits.UPOCPAuditTests.test_theorem_counterexamples_are_retained) ... ok

----------------------------------------------------------------------
Ran 4 tests in 4.493s

OK

````
