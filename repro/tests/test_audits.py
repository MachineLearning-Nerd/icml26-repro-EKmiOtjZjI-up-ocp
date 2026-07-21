import json
import subprocess
import sys
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


class UPOCPAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for script in ("audit_axp.py", "audit_pareto.py", "audit_sinusoid.py", "audit_theorems.py", "gate.py"):
            subprocess.run([sys.executable, f"repro/src/{script}"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)

    def test_axp_table_level_literal_update(self):
        p = json.loads((ROOT / "outputs/axp_audit.json").read_text())
        self.assertAlmostEqual(p["UP_algorithm1_literal"]["coverage"], 0.932, delta=0.003)
        self.assertAlmostEqual(p["UP_algorithm1_literal"]["mean_set_size"], 14.8, delta=0.3)
        self.assertEqual(p["UP_algorithm1_literal"]["longest_error_streak"], 4)

    def test_source_alpha_adjustment_is_material(self):
        p = json.loads((ROOT / "outputs/axp_audit.json").read_text())
        self.assertTrue(p["source_adjustment_changes_trajectory"])
        self.assertGreater(p["source_adjustment_max_radius_delta"], 1.0)

    def test_pareto_and_sinusoid(self):
        p = json.loads((ROOT / "outputs/pareto_audit.json").read_text())
        s = json.loads((ROOT / "outputs/sinusoid_audit.json").read_text())
        self.assertTrue(p["UP_dominates_KT_every_shared_target"])
        self.assertTrue(s["up_tracks_volatility"])
        self.assertTrue(s["up_matches_or_beats_best_tuned_pcontrol_size"])

    def test_theorem_counterexamples_are_retained(self):
        p = json.loads((ROOT / "outputs/theorem_audit.json").read_text())
        self.assertFalse(p["theorem_4_3_all_cells_pass"])
        self.assertFalse(p["theorem_4_4_all_cells_pass"])
        self.assertGreater(p["max_regret_ratio"], 1.0)
        self.assertGreater(p["max_coverage_ratio"], 1.0)


if __name__ == "__main__":
    unittest.main()
