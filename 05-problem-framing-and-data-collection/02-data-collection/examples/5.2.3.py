from sklearn.metrics import cohen_kappa_score
rater_a = [0, 0, 1, 1]
rater_b = [0, 1, 1, 1]
print(sum(a == b for a,b in zip(rater_a,rater_b)), "of", len(rater_a))
print(round(cohen_kappa_score(rater_a, rater_b), 6))
