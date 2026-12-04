"""Verify the current Chapter 00–40 route through its rendered controls."""
import json
from check_sequential_route import audit


if __name__ == "__main__":
    result = audit()
    print(json.dumps({key:value for key,value in result.items() if key != "order"}, indent=2))

