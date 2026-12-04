for value in [4,None,0]:
    missing = value is None
    print(4 if missing else value, int(missing))
