import json
from pathlib import Path

SCHEMA_VERSION = 1


def _validate_state(state):
    if not isinstance(state, dict):
        raise ValueError("Save file must contain a JSON object.")
    if state.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported or missing schema version.")

    teams = state.get("teams")
    fixtures = state.get("fixtures")
    if not isinstance(teams, list) or not isinstance(fixtures, list):
        raise ValueError("Save file must contain teams and fixtures lists.")

    team_ids = set()
    team_names = set()
    for team in teams:
        if not isinstance(team, dict) or set(team) != {"id", "name"}:
            raise ValueError("Invalid team record.")
        if not isinstance(team["id"], str) or not team["id"].startswith("TM"):
            raise ValueError("Invalid team ID.")
        if not isinstance(team["name"], str) or not 2 <= len(team["name"].strip()) <= 30:
            raise ValueError("Invalid team name.")
        if team["id"] in team_ids:
            raise ValueError("Duplicate team ID.")
        normalized = team["name"].strip().casefold()
        if normalized in team_names:
            raise ValueError("Duplicate team name.")
        team_ids.add(team["id"])
        team_names.add(normalized)

    fixture_ids = set()
    pairs = set()
    for fixture in fixtures:
        if not isinstance(fixture, dict):
            raise ValueError("Invalid fixture record.")
        required = {"id", "home_team", "away_team", "status"}
        if not required.issubset(fixture):
            raise ValueError("Fixture is missing required fields.")
        fixture_id = fixture["id"]
        home_id = fixture["home_team"]
        away_id = fixture["away_team"]
        status = fixture["status"]
        if not all(isinstance(value, str) for value in (fixture_id, home_id, away_id, status)):
            raise ValueError("Fixture fields must be text.")
        if fixture_id in fixture_ids:
            raise ValueError("Duplicate fixture ID.")
        if home_id not in team_ids or away_id not in team_ids or home_id == away_id:
            raise ValueError("Fixture references invalid teams.")
        pair = tuple(sorted((home_id, away_id)))
        if pair in pairs:
            raise ValueError("Duplicate team pairing.")
        pairs.add(pair)
        fixture_ids.add(fixture_id)

        if status == "pending":
            if "home_score" in fixture or "away_score" in fixture:
                raise ValueError("Pending fixture cannot contain scores.")
            if set(fixture) != required:
                raise ValueError("Unexpected pending fixture fields.")
        elif status == "played":
            if set(fixture) != required | {"home_score", "away_score"}:
                raise ValueError("Played fixture must contain both scores only.")
            for score in (fixture["home_score"], fixture["away_score"]):
                if not isinstance(score, int) or isinstance(score, bool) or score < 0:
                    raise ValueError("Invalid fixture score.")
        else:
            raise ValueError("Invalid fixture status.")

    return {"teams": teams, "fixtures": fixtures}


def save_state(path, teams, fixtures):
    state = {
        "schema_version": SCHEMA_VERSION,
        "teams": teams,
        "fixtures": fixtures
    }
    _validate_state(state)
    Path(path).write_text(json.dumps(state, indent=2), encoding="utf-8")


def load_state(path):
    state = json.loads(Path(path).read_text(encoding="utf-8"))
    validated = _validate_state(state)
    return validated["teams"], validated["fixtures"]
