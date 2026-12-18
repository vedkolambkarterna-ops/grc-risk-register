import unittest
from risk import score, prioritize

def row(id="R01", likelihood="4", impact="5"):
    return dict(id=id, asset="Identity", scenario="Unauthorized access",
                likelihood=likelihood, impact=impact, owner="IT", treatment="mitigate")

class RiskTests(unittest.TestCase):
    def test_invalid_ratings_and_incomplete_rows(self):
        for invalid in (row(impact=2.5), row(likelihood=True), {**row(), "owner": None}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                score(invalid)

    def test_critical(self):
        self.assertEqual(score(row())["level"], "critical")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            score(row(likelihood="6"))

    def test_order(self):
        self.assertEqual(prioritize([row("R02", "1", "1"), row()])[0]["id"], "R01")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            prioritize([row(), row()])

if __name__ == "__main__":
    unittest.main()
