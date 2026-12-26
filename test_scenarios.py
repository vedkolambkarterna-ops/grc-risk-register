import unittest
from scenarios import scenarios


class ScenarioTests(unittest.TestCase):
    def test_sample_comparison(self):
        values = list(scenarios().values())
        self.assertEqual([rows[0]["id"] for rows in values], ["R01", "R01", "R02", "R02"])
        self.assertEqual(values[2][1]["score"], 10)
