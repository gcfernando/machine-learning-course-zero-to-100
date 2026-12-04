rows = [(1,"A","North"),(2,"A","North"),(3,"B","Center"),(4,"B","Center"),(5,"C","South"),(6,"C","South")]
random_train = rows[::2]
random_valid = rows[1::2]
print("random shared", sorted({r[1] for r in random_train} & {r[1] for r in random_valid}))
cutoff = 5
train = [r for r in rows if r[0]+2 < cutoff]
valid = [r for r in rows if r[0] >= cutoff]
print("mature train days", [r[0] for r in train])
print("future days", [r[0] for r in valid])
