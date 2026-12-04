raw = {'id':'00123','region':'NA','amount':'1,25'}
print(raw['id'],raw['region'],float(raw['amount'].replace(',','.')))
print(int(raw['id']))
