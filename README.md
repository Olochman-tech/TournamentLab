# TournamentLab

TournamentLab is a Python command-line Esports League Manager for running a single round-robin tournament.

## Features

- Register 4–8 teams with trimmed, case-insensitive unique names.
- Assign stable team IDs and fixture IDs.
- Generate each unordered team pairing exactly once.
- Record nonnegative integer scores once per fixture.
- Calculate standings from match records (the match records are the source of truth).
- Rank teams by points, goal difference, goals for, then normalized team name.
- Save and load JSON data with schema version 1 and validation.
- Show season progress and the champion only after every fixture has been played.
- Run a seeded demo simulation on copied data without changing the real tournament.

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run

From the project directory:

```bash
python3 main.py
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Main design decisions

1. Team IDs are stable references; names are display values and may change.
2. Fixture IDs make result entry and fixture lookup unambiguous.
3. A single round-robin uses each unordered pair once. `itertools.combinations` generates those pairs.
4. Standings are recalculated from played fixtures. Team points are not stored separately, preventing stale or manually altered standings.
5. `record_result` validates the fixture and both scores before changing the fixture, so rejected input does not partially update state.
6. JSON loading validates data before the CLI replaces its active team and fixture lists.
7. The champion is announced only when all fixtures are played.

## AI learning log

Complete this section honestly with the AI assistance you used and what you personally reviewed or changed.

- AI tool used:
- What I asked it to help explain or review:
- Concepts I learned:
- Changes I made myself:
- Parts I can explain during the project defence:
