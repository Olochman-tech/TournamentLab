import random
from copy import deepcopy


def simulate_demo(fixtures, seed=2026):
    simulated = deepcopy(fixtures)
    rng = random.Random(seed)

    for fixture in simulated:
        if fixture["status"] == "pending":
            fixture["home_score"] = rng.randint(0, 4)
            fixture["away_score"] = rng.randint(0, 4)
            fixture["status"] = "played"

    return simulated
