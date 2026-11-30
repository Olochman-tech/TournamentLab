import unittest
from tournament.fixtures import generate_fixtures, find_fixture, record_result, is_valid_score


class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.teams = [
            {"id": "TM001", "name": "Thunder"},
            {"id": "TM002", "name": "Comets"},
            {"id": "TM003", "name": "Phoenix"},
            {"id": "TM004", "name": "Rockets"}
        ]
        self.fixtures = []

    def test_four_teams_make_six_fixtures(self):
        self.assertEqual(len(generate_fixtures(self.teams, self.fixtures)), 6)

    def test_fixture_ids_are_sequential(self):
        generate_fixtures(self.teams, self.fixtures)
        self.assertEqual(self.fixtures[-1]["id"], "FX006")

    def test_each_pair_once(self):
        generate_fixtures(self.teams, self.fixtures)
        pairs = [frozenset((f["home_team"], f["away_team"])) for f in self.fixtures]
        self.assertEqual(len(pairs), len(set(pairs)))

    def test_find_fixture(self):
        generate_fixtures(self.teams, self.fixtures)
        self.assertEqual(find_fixture(self.fixtures, "FX002")["id"], "FX002")
        self.assertIsNone(find_fixture(self.fixtures, "FX999"))

    def test_valid_scores(self):
        for score in (0, 1, 99):
            self.assertTrue(is_valid_score(score))
        for score in (-1, 1.5, True, "2"):
            self.assertFalse(is_valid_score(score))

    def test_record_result(self):
        generate_fixtures(self.teams, self.fixtures)
        fixture = record_result(self.fixtures, "FX001", 2, 1)
        self.assertEqual(fixture["status"], "played")
        self.assertEqual(fixture["home_score"], 2)

    def test_invalid_result_does_not_mutate(self):
        generate_fixtures(self.teams, self.fixtures)
        before = self.fixtures[0].copy()
        with self.assertRaises(ValueError):
            record_result(self.fixtures, "FX001", -1, 2)
        self.assertEqual(self.fixtures[0], before)

    def test_cannot_record_twice(self):
        generate_fixtures(self.teams, self.fixtures)
        record_result(self.fixtures, "FX001", 1, 0)
        with self.assertRaises(ValueError):
            record_result(self.fixtures, "FX001", 0, 1)

    def test_reject_bad_team_count(self):
        with self.assertRaises(ValueError):
            generate_fixtures(self.teams[:3], self.fixtures)


if __name__ == "__main__":
    unittest.main()
