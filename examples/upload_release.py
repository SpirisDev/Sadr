# This is the example of Release class, I stated using this instead of PyPI and GitHub individually

from sadr import Release

# Here, unlike the PyPI examples, here its mandatory for creds dictionary
creds = {
    "name": "Example",
    "commit_msg": "x.y.z",
    "url": "https://github.com/<USERNAME>/<REPO>.git",
    "pypi_token": "pypi-token"
}

# just gives the name of release
p = Release(creds["name"])

# releases the code properly
p.release(creds)