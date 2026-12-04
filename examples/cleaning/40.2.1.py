service = ' STD '.strip().lower()
aliases = {'std': 'standard'}
print(aliases.get(service, service))
