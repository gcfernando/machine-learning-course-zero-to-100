allowed = ['A', 'B']
scores={'A':0.4,'B':0.9,'C':0.7}
print(max(allowed,key=scores.get) if allowed else 'abstain')
