scores = [.2,.45,.6,.8]
for threshold in [.5,.4]:
    decisions = [int(score>=threshold) for score in scores]
    print(threshold,decisions,sum(decisions))
