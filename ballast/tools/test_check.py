"""Bounded regression controls for research identities and preserved status summaries."""
import re
import unittest
from pathlib import Path
import check


class CheckerRegression(unittest.TestCase):
    def test_retained_identity_not_release_but_new_labels_still_fail(self):
        examples = [
            ("evidence/2026-10-19-cross-region-events.json", "bounded-" + "v" + "8-model"),
            ("evidence/2026-10-20-rollover-events.json", "bounded-" + "v" + "8-isolate"),
            ("evidence/2026-11-19-compensation-owner-fence.json", "ballast-synthetic-2026-11-19-" + "v" + "1"),
        ]
        release = "v" + "99.1"
        for path, identity in examples:
            with self.subTest(path=path):
                self.assertIsNone(re.search(r"\bv\d+(?:\.\d+)*\b", check.version_label_text(path, '"' + identity + '"'), re.I))
                self.assertIsNotNone(re.search(r"\bv\d+(?:\.\d+)*\b", check.version_label_text(path, '"' + identity + '" ' + release), re.I))
                self.assertIsNotNone(re.search(r"\bv\d+(?:\.\d+)*\b", check.version_label_text("unrelated.json", '"' + identity + '"'), re.I))
                self.assertIsNotNone(re.search(r"\bv\d+(?:\.\d+)*\b", check.version_label_text(path, identity), re.I))

    def test_preserved_summary_is_not_a_second_ledger(self):
        path = "2026-09-06-w36-maintenance-log.md"
        text = (check.ROOT / path).read_text(encoding="utf-8")
        self.assertEqual(check.validate_monthly_maintenance(path, text), [])
        self.assertTrue(check.validate_monthly_maintenance("other.md", text))
        conflict = text.rsplit("Monthly Maintenance Status: PARTIAL", 1)
        self.assertTrue(check.validate_monthly_maintenance(path, "Monthly Maintenance Status: COMPLETED".join(conflict)))
        self.assertTrue(check.validate_monthly_maintenance(path, text + "\nMonthly Maintenance Status: PARTIAL\n"))

    def test_completed_ledger_still_requires_real_validation(self):
        text = "\n".join([
            "Monthly Maintenance Status: COMPLETED",
            "Maintenance Coverage: scoped",
            "Maintenance Change Log: corrected",
            "Maintenance Validation: NOT_RUN",
            "Maintenance Unresolved: NONE",
        ])
        self.assertTrue(check.validate_monthly_maintenance("new.md", text))


if __name__ == "__main__":
    unittest.main()
