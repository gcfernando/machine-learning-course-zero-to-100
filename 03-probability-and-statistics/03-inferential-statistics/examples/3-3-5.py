loads = [[5, 15], [5, 15]]
print(sum(len(arm) for arm in loads), 'vans')
print(sum(sum(arm) for arm in loads), 'parcels')
