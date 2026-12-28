import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_laki_runtime_contract as contract


class LakiRuntimeContractConsistencyTests(unittest.TestCase):
    def test_current_proposal_is_internally_consistent_and_stays_inactive(self):
        errors = contract.audit(ROOT)
        self.assertEqual(errors, [], "\\n".join(errors))

    def test_course_counts_are_the_two_reviewed_inventory_counts(self):
        self.assertEqual(contract.EXPECTED, {"laki-course-1": 9, "laki-course-2": 40})


if __name__ == "__main__":
    unittest.main()
