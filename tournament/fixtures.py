from itertools import combinations


def _next_fixture_number(fixtures):
    numbers = []
    for fixture in fixtures:
        fixture_id = fixture.get("id", "")
        if fixture_id.startswith("FX") and fixture_id[2:].isdigit():
            numbers.append(int(fixture_id[2:]))
    return max(numbers, default=0) + 1


def generate_fixtures(teams, fixtures=None):
    if fixtures is None:
        fixtures = []

    if not 4 <= len(teams) <= 8:
        raise ValueError("Register between 4 and 8 teams before generating fixtures.")

    if fixtures:
        raise ValueError("Fixtures have already been generated.")

    fixture_number = _next_fixture_number(fixtures)
    new_fixtures = []

    for home_team, away_team in combinations(teams, 2):
        new_fixtures.append({
            "id": f"FX{fixture_number:03d}",
            "home_team": home_team["id"],
            "away_team": away_team["id"],
            "status": "pending"
        })
        fixture_number += 1

    fixtures.extend(new_fixtures)
    return new_fixtures


def find_fixture(fixtures, fixture_id):
    for fixture in fixtures:
        if fixture["id"] == fixture_id:
            return fixture
    return None


def is_valid_score(score):
    return isinstance(score, int) and not isinstance(score, bool) and score >= 0


def record_result(fixtures, fixture_id, home_score, away_score):
    fixture = find_fixture(fixtures, fixture_id)

    if fixture is None:
        raise ValueError("Fixture not found.")
    if fixture["status"] == "played":
        raise ValueError("This fixture already has a result.")
    if not is_valid_score(home_score) or not is_valid_score(away_score):
        raise ValueError("Scores must be nonnegative integers.")

    fixture["home_score"] = home_score
    fixture["away_score"] = away_score
    fixture["status"] = "played"
    return fixture
