places = {'A':(51,10),'B':(92,11)}
for key,(lat,lon) in places.items():
    print(key, -90<=lat<=90 and -180<=lon<=180)
print('C' in places)
