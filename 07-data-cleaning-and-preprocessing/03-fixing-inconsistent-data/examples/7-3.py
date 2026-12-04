original = [(2,'kg'),(750,'g')]
factors = {'kg':1,'g':0.001}
print([value*factors[unit] for value,unit in original])
