mapping = {'y':True,'n':False}
for raw in ['Y','N','']:
    print(repr(raw),mapping.get(raw.lower()))
