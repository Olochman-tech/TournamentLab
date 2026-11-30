import unittest
from tournament.standings import calculate_standings, season_status


class StandingsTests(unittest.TestCase):
    def setUp(self):
        self.teams = [
            {"id": "TM001", "name": "Red"},
            {"id": "TM002", "name": "Blue"},
            {"id": "TM003", "name": "Green"}
        ]
        self.fixtures = [
            {"id": "FX001", "home_team": "TM001", "away_team": "TM002",
             "status": "played", "home_score": 2, "away_score": 0},
            {"id": "FX002", "home_team": "TM002", "away_team": "TM003",
             "status": "played", "home_score": 1, "away_score": 1},
            {"id": "FX003", "home_team": "TM001", "away_team": "TM003",
             "status": "played", "home_score": 0, "away_score": 1}
        ]

    def test_table_stats_and_order(self):
        rows = calculate_standings(self.teams, self.fixtures)
        self.assertEqual(rows[0]["name"], "Green")
        self.assertEqual(rows[0]["points"], 4)
        self.assertEqual(rows[1]["name"], "Red")
        self.assertEqual(rows[1]["points"], 3)
        self.assertEqual(rows[2]["name"], "Blue")
        self.assertEqual(rows[2]["points"], 1)

    def test_pending_match_not_counted(self):
        fixtures = self.fixtures + [
            {"id": "FX004", "home_team": "TM001", "away_team": "TM002",
             "status": "pending"}
        ]
        rows = calculate_standings(self.teams, fixtures)
        self.assertEqual(rows[0]["played"], 2)

    def test_season_status(self):
        self.assertEqual(season_status([]), "No fixtures generated")
        self.assertEqual(season_status(self.fixtures), "Complete")
        pending = [{"id": "FX004", "home_team": "TM001", "away_team": "TM002", "status": "pending"}]
        self.assertEqual(season_status(self.fixtures + pending), "In progress")


if __name__ == "__main__":
    unittest.main()
