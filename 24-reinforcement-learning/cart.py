"""Train an exploratory cart, freeze its table, compare two policies on matched seeds."""
import random
from statistics import mean

def episode(seed, values, training=False, baseline=False):
    rng = random.Random(seed)
    state, total = 0, 0
    for step in range(10):
        explore = training and rng.random() < .25
        action = rng.randrange(2) if explore or baseline else max(range(2), key=lambda a: values[state][a])
        # Action 0 picks up one point at this station and ends. Action 1 moves on.
        if action == 0:
            next_state, reward, terminated = state, 1, True
        else:
            next_state = min(3,state + int(rng.random() < .8))
            terminated = next_state == 3
            reward = 8 if terminated else -1
        total += reward
        if training:
            target = reward if terminated else reward + .95*max(values[next_state])
            values[state][action] += .2*(target-values[state][action])
        if terminated:
            return total, next_state == 3, False
        state = next_state
    return total, False, True

q = [[0.0,0.0] for _ in range(4)]
for seed in range(4000):
    episode(seed,q,training=True)
frozen = tuple(tuple(row) for row in q)
for baseline in (True,False):
    outcomes = [episode(seed,frozen,baseline=baseline) for seed in range(10000,10200)]
    print("random" if baseline else "greedy", "episodes", len(outcomes),
          "mean return", round(mean(r[0] for r in outcomes),3),
          "delivered", sum(r[1] for r in outcomes), "truncated", sum(r[2] for r in outcomes))
assert frozen == tuple(tuple(row) for row in q)
