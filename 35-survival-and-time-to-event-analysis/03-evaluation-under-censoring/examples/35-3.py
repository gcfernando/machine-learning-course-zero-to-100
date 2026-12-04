early_event = 1
earlier_score,later_score=0.8,0.2
if not early_event:
    result = 'unknown'
elif earlier_score > later_score:
    result = 'concordant'
elif earlier_score < later_score:
    result = 'discordant'
else:
    result = 'tied prediction'
print(result)
