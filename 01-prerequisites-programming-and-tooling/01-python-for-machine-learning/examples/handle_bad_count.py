from parcel_tools import parse_count
try:
    count = parse_count("many")
except ValueError as error:
    print("review raw count", "many")
    print(str(error))
