query = 1
knots=[2,4]
basis=[query]+[max(query-k,0) for k in knots]
print(basis)
cutoff=5
known_events=[(1,1,2),(4,6,8),(3,3,4)]
window=[value for event,available,value in known_events if cutoff-3<event<=cutoff and available<=cutoff]
print(window,sum(window)/len(window) if window else None)
assert window==[4]
