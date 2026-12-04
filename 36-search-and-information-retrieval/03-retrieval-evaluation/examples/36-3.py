relevance = [0, 1, 1]
hits=[i for i,flag in enumerate(relevance,start=1) if flag]
print(1/hits[0] if hits else 0)
