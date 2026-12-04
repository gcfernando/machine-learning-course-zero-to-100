for n in [1,2,5,10]:
    expanded = sum(range(1,n+1))
    compact = n*(n+1)//2
    print(n,expanded,compact)
    assert expanded==compact
A = [[1,1],[2,2]]
print("duplicate columns",all(row[0]==row[1] for row in A))
