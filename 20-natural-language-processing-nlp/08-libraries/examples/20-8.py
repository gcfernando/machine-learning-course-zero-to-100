from importlib.metadata import version,PackageNotFoundError
query = "scikit-learn"
try:
    installed=version(query)
except PackageNotFoundError:
    installed=None
print(query,installed)
print("available",installed is not None)
