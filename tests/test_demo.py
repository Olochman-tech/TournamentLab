import unittest
from tournament.demo import simulate_demo


class DemoTests(unittest.TestCase):
    def test_demo_is_reproducible_and_does_not_mutate_real_fixtures(self):
        fixtures = [
            {"id": "FX001", "home_team": "TM001", "away_team": "TM002", "status": "pending"},
            {"id": "FX002", "home_team": "TM001", "away_team": "TM003", "status": "pending"}
        ]
        original = [fixture.copy() for fixture in fixtures]
        first = simulate_demo(fixtures, seed=10)
        second = simulate_demo(fixtures, seed=10)
        self.assertEqual(first, second)
        self.assertEqual(fixtures, original)
        self.assertTrue(all(fixture["status"] == "played" for fixture in first))


if __name__ == "__main__":
    unittest.main()
