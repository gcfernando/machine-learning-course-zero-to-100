query = "unknown"
baskets=[{"bread","milk"},{"bread","milk"},{"bread"},{"eggs"}]
antecedent=sum(query in b for b in baskets)
consequent=sum("milk" in b for b in baskets)
joint=sum(query in b and "milk" in b for b in baskets)
support=joint/len(baskets)
confidence=joint/antecedent if antecedent else None
lift=confidence/(consequent/len(baskets)) if confidence is not None and consequent else None
print(joint,len(baskets),round(support,4))
print(round(confidence,4) if confidence is not None else None,round(lift,4) if lift is not None else None)
assert joint<=antecedent and joint<=consequent
