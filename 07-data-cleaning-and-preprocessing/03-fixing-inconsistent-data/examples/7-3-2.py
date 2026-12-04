aliases = {'std':'standard','standard':'standard'}
for raw in [' STD ','standard','standrd']:
    print(raw.strip(),aliases.get(raw.strip().lower(),'review'))
