from importlib.metadata import version,PackageNotFoundError
query = "numpy"
try:
    installed=version(query)
except PackageNotFoundError:
    installed=None
print(query,installed)
print("available",installed is not None)
