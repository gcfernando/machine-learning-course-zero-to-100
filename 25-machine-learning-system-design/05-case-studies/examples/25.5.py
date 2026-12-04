candidates = [("A",.9,"books"),("B",.8,"books"),("C",.7,"food")]
selected = []
seen_categories = set()
for item,score,category in sorted(candidates,key=lambda r:-r[1]):
    if category not in seen_categories:
        selected.append(item)
        seen_categories.add(category)
print(selected)
