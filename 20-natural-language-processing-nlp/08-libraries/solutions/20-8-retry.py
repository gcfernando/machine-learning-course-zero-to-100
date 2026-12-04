from importlib.metadata import version,PackageNotFoundError
query = "course-example-package-does-not-exist"
try:
    installed=version(query)
except PackageNotFoundError:
    installed=None
print(query,installed)
print("available",installed is not None)
