names = ['North Dock','north  dock','North Docks']
print([' '.join(x.casefold().split()) for x in names])
