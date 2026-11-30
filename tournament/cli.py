import json
from pathlib import Path

from tournament.teams import register_team
from tournament.fixtures import generate_fixtures, find_fixture, record_result
from tournament.standings import calculate_standings, season_status
from tournament.storage import save_state, load_state
from tournament.demo import simulate_demo

SAVE_FILE = Path("tournament_data.json")


def show_fixtures(teams, fixtures):
    team_names = {team["id"]: team["name"] for team in teams}
    if not fixtures:
        print("No fixtures generated.")
        return
    for fixture in fixtures:
        home = team_names[fixture["home_team"]]
        away = team_names[fixture["away_team"]]
        if fixture["status"] == "played":
            score = f'{fixture["home_score"]} - {fixture["away_score"]}'
        else:
            score = "pending"
        print(f'{fixture["id"]}: {home} vs {away} | {score}')


def show_table(teams, fixtures):
    rows = calculate_standings(teams, fixtures)
    print("\nPos Team                 P  W  D  L  GF GA GD Pts")
    print("-" * 53)
    for position, row in enumerate(rows, start=1):
        print(
            f'{position:>3} {row["name"]:<20} '
            f'{row["played"]:>2} {row["wins"]:>2} {row["draws"]:>2} '
            f'{row["losses"]:>2} {row["gf"]:>3} {row["ga"]:>2} '
            f'{row["gd"]:>3} {row["points"]:>3}'
        )
    print(f'\nSeason: {season_status(fixtures)}')
    if season_status(fixtures) == "Complete" and rows:
        print(f'Champion: {rows[0]["name"]}')


def run():
    teams = []
    fixtures = []

    while True:
        print("\n=== TournamentLab ===")
        print("1. Register team")
        print("2. Generate fixtures")
        print("3. View fixtures")
        print("4. Record match result")
        print("5. View league table")
        print("6. Save tournament")
        print("7. Load tournament")
        print("8. Exit")
        print("9. Run demo simulation (does not change your tournament)")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            if fixtures:
                print("Teams cannot be added after fixtures are generated.")
                continue
            name = input("Team name: ")
            try:
                team = register_team(teams, name)
                print(f'Registered {team["name"]} with ID {team["id"]}.')
            except ValueError as error:
                print(error)

        elif choice == "2":
            try:
                created = generate_fixtures(teams, fixtures)
                print(f"Generated {len(created)} fixtures.")
            except ValueError as error:
                print(error)

        elif choice == "3":
            show_fixtures(teams, fixtures)

        elif choice == "4":
            fixture_id = input("Fixture ID: ").strip().upper()
            fixture = find_fixture(fixtures, fixture_id)
            if fixture is None:
                print("Fixture not found.")
                continue
            if fixture["status"] == "played":
                print("This fixture already has a result.")
                continue
            try:
                home_score = int(input("Home score: ").strip())
                away_score = int(input("Away score: ").strip())
                record_result(fixtures, fixture_id, home_score, away_score)
                print("Result recorded.")
            except ValueError as error:
                print(f"Invalid result: {error}")

        elif choice == "5":
            if not teams:
                print("Register teams first.")
            else:
                show_table(teams, fixtures)

        elif choice == "6":
            try:
                save_state(SAVE_FILE, teams, fixtures)
                print(f"Saved to {SAVE_FILE}.")
            except (ValueError, OSError) as error:
                print(f"Could not save: {error}")

        elif choice == "7":
            try:
                loaded_teams, loaded_fixtures = load_state(SAVE_FILE)
                teams, fixtures = loaded_teams, loaded_fixtures
                print(f"Loaded tournament from {SAVE_FILE}.")
            except (ValueError, OSError, json.JSONDecodeError) as error:
                print(f"Could not load: {error}")

        elif choice == "8":
            print("Good luck with your tournament!")
            break

        elif choice == "9":
            if not fixtures:
                print("Generate fixtures first.")
                continue
            demo_fixtures = simulate_demo(fixtures, seed=2026)
            print("Demo simulation (your real fixtures were not changed):")
            show_fixtures(teams, demo_fixtures)
            show_table(teams, demo_fixtures)

        else:
            print("Invalid choice. Enter a number from 1 to 8.")
