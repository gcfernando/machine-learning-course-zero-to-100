"""Train a one-parameter model with bounded client gradients and a release budget."""
import argparse
from dataclasses import dataclass
import json
import math
import random
from secrets import SystemRandom
from statistics import mean

CLIENTS = 16
ROUNDS = 8
BOUND = 1.0


@dataclass
class Accountant:
    limit: float
    spent: float = 0.0

    def charge(self, epsilon):
        if not math.isfinite(epsilon) or epsilon <= 0 or self.spent + epsilon > self.limit:
            raise ValueError("Invalid or exhausted release budget")
        self.spent += epsilon


def clipped_gradient(records, slope):
    # Average within one client before imposing a bound on that client's contribution.
    raw = mean(x*(slope*x-y) for x,y in records)
    return min(BOUND,max(-BOUND,raw))


def release(gradients, epsilon, budget, rng):
    if len(gradients) != CLIENTS or not all(math.isfinite(g) and abs(g)<=BOUND for g in gradients):
        raise ValueError("Expected one bounded scalar for each public client slot")
    budget.charge(epsilon)
    sensitivity = 2*BOUND/CLIENTS
    scale = sensitivity/epsilon
    noise = rng.expovariate(1/scale) * rng.choice((-1,1))
    return mean(gradients) + noise


def fixture(seed):
    rng = random.Random(seed)
    groups = []
    for _ in range(CLIENTS):
        offset = rng.uniform(-.1,.1)
        group = []
        for _ in range(5):
            x = rng.uniform(.5,1.5)
            group.append((x,2*x + offset + rng.uniform(-.1,.1)))
        groups.append(group)
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private-noise", action="store_true", help="Use system randomness instead of the published replay seed")
    args = parser.parse_args()
    train, test = fixture(17), fixture(29)
    rng = SystemRandom() if args.private_noise else random.Random(37)
    accountant = Accountant(limit=4.0)
    slope = 0.0
    for _ in range(ROUNDS):
        updates = [clipped_gradient(client,slope) for client in train]
        slope -= .5 * release(updates,.5,accountant,rng)
    sensitivity = 2*BOUND/CLIENTS
    low = [-BOUND]*CLIENTS
    high = [BOUND]+low[1:]
    assert math.isclose(mean(high)-mean(low),sensitivity)
    try:
        release(low, .5, accountant, rng)
    except ValueError:
        pass
    else:
        raise AssertionError("Ninth release exceeded declared budget")
    assert accountant.spent == 4.0
    test_rows = [row for client in test for row in client]
    print(json.dumps(dict(noise="system" if args.private_noise else "public replay seed",
                          rounds=ROUNDS, clients=CLIENTS, sensitivity=sensitivity, laplace_scale=sensitivity/.5,
                          composed_epsilon=accountant.spent, delta=0, slope=slope,
                          test_mae=mean(abs(slope*x-y) for x,y in test_rows),
                          zero_baseline_mae=mean(abs(y) for x,y in test_rows)), indent=2))


if __name__ == "__main__":
    main()
