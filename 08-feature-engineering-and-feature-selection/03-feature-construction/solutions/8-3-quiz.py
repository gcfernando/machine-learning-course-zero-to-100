query = (4,10)
items,weight_kg=query
if items<=0:
    raise ValueError("positive item count required")
print(round(weight_kg/items,3))
print("kg per item")
