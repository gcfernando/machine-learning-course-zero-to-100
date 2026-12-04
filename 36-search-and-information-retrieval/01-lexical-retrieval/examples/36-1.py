query = 'filter'
docs=['clean filter filter','valve filter','inspect hose']
print([i for i,doc in enumerate(docs) if query in doc.split()])
