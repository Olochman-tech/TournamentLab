def _next_team_number(teams):
    numbers = []
    for team in teams:
        team_id = team.get("id", "")
        if team_id.startswith("TM") and team_id[2:].isdigit():
            numbers.append(int(team_id[2:]))
    return max(numbers, default=0) + 1


def register_team(teams, name):
    if not isinstance(name, str):
        raise ValueError("Team name must be text.")

    clean_name = name.strip()
    if not 2 <= len(clean_name) <= 30:
        raise ValueError("Team name must contain 2 to 30 characters.")

    normalized = clean_name.casefold()
    if any(team["name"].strip().casefold() == normalized for team in teams):
        raise ValueError("A team with that name already exists.")

    team_id = f"TM{_next_team_number(teams):03d}"
    team = {"id": team_id, "name": clean_name}
    teams.append(team)
    return team
