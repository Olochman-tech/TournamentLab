import json
import tempfile
import unittest
from pathlib import Path
from tournament.storage import save_state, load_state


class StorageTests(unittest.TestCase):
    def test_save_and_load(self):
        teams = [{"id": "TM001", "name": "Thunder"}, {"id": "TM002", "name": "Comets"}]
        fixtures = [{"id": "FX001", "home_team": "TM001", "away_team": "TM002",
                     "status": "played", "home_score": 2, "away_score": 0}]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.json"
            save_state(path, teams, fixtures)
            loaded_teams, loaded_fixtures = load_state(path)
        self.assertEqual(loaded_teams, teams)
        self.assertEqual(loaded_fixtures, fixtures)

    def test_reject_invalid_score_in_save_file(self):
        state = {
            "schema_version": 1,
            "teams": [{"id": "TM001", "name": "Thunder"}, {"id": "TM002", "name": "Comets"}],
            "fixtures": [{"id": "FX001", "home_team": "TM001", "away_team": "TM002",
                          "status": "played", "home_score": True, "away_score": 0}]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps(state), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_state(path)


if __name__ == "__main__":
    unittest.main()
