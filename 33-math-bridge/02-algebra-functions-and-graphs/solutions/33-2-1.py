for parcels in [0, 1, 2, 3]:
    minutes = 2 + 3 * parcels
    fits = minutes <= 7
    print(parcels, minutes, fits)
