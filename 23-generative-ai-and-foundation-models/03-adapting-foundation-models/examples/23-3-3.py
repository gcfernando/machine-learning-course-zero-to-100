query = 'parcel'
docs={'A':'parcel weight','B':'train departure'}
print([k for k,s in docs.items() if query in s.split()])
