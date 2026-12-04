population = {"A": 80,"B": 20}
sample = {"A": 90,"B": 10}
for group in population:
    print(group, sample[group]/sum(sample.values()), population[group]/sum(population.values()))
