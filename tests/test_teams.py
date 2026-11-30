import unittest
from tournament.teams import register_team


class TeamTests(unittest.TestCase):
    def test_register_team_and_id(self):
        teams = []
        team = register_team(teams, " Thunder ")
        self.assertEqual(team, {"id": "TM001", "name": "Thunder"})

    def test_id_not_reused_after_deletion(self):
        teams = [
            {"id": "TM001", "name": "Thunder"},
            {"id": "TM003", "name": "Phoenix"}
        ]
        self.assertEqual(register_team(teams, "Comets")["id"], "TM004")

    def test_duplicate_name_case_insensitive(self):
        teams = [{"id": "TM001", "name": "Thunder"}]
        with self.assertRaises(ValueError):
            register_team(teams, " thunder ")

    def test_reject_empty_or_short_name(self):
        for name in ("", " ", "A"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                register_team([], name)

    def test_reject_long_name(self):
        with self.assertRaises(ValueError):
            register_team([], "T" * 31)


if __name__ == "__main__":
    unittest.main()
