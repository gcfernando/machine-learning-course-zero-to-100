for parcels in [0, 1, 2, 3]:
    minutes = 1 + 2 * parcels
    fits = minutes <= 5
    print(parcels, minutes, fits)
