gradients = [[1.,2.],[3.,4.]]
widths = {len(row) for row in gradients}
assert len(widths)==1
summed = [sum(parts) for parts in zip(*gradients)]
mean = [value/len(gradients) for value in summed]
print(summed,mean)
