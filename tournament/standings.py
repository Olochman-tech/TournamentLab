def calculate_standings(teams, fixtures):
    table = {
        team["id"]: {
            "id": team["id"],
            "name": team["name"],
            "played": 0,
            "wins": 0,
            "draws": 0,
            "losses": 0,
            "gf": 0,
            "ga": 0,
            "gd": 0,
            "points": 0
        }
        for team in teams
    }

    for fixture in fixtures:
        if fixture["status"] != "played":
            continue

        home = table[fixture["home_team"]]
        away = table[fixture["away_team"]]
        home_score = fixture["home_score"]
        away_score = fixture["away_score"]

        home["played"] += 1
        away["played"] += 1
        home["gf"] += home_score
        home["ga"] += away_score
        away["gf"] += away_score
        away["ga"] += home_score

        if home_score > away_score:
            home["wins"] += 1
            home["points"] += 3
            away["losses"] += 1
        elif home_score < away_score:
            away["wins"] += 1
            away["points"] += 3
            home["losses"] += 1
        else:
            home["draws"] += 1
            away["draws"] += 1
            home["points"] += 1
            away["points"] += 1

    rows = list(table.values())
    for row in rows:
        row["gd"] = row["gf"] - row["ga"]

    rows.sort(key=lambda row: (
        -row["points"],
        -row["gd"],
        -row["gf"],
        row["name"].casefold()
    ))
    return rows


def season_status(fixtures):
    if not fixtures:
        return "No fixtures generated"
    if all(fixture["status"] == "played" for fixture in fixtures):
        return "Complete"
    return "In progress"
