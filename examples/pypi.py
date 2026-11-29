# Here we will do the simplest possible release, even I use this one
from sadr import PyPI_Up

# I suggest we use dictionaries, though I use direct entries, but its cleaner

creds = {
    "dir_name": "Example",
    "pypi_token": "pypi-token-here"
}

p = PyPI_Up(creds["dir_name"])

# Validates if you have the README and pyproject.toml in the directory
# without one of them, PyPI will throw tantrums
p.val()

# Inspects some metadata: name, size and suffix
p.inspect()

# Checks if you have twine
p.check_twine()

# Builds the dist/ and egg/ files I think what we call it
p.build()

# Checks the validity of dist/ and returns "PASSED" if valid
p.check()

# Uploads using the token
p.upload(creds["pypi_token"])

# Now we manage :)
from sadr import PyPI_Manage

m = PyPI_Manage(creds["dir_name"])

# Installs a package
m.package("spurs-math")     # Check `Spurs-math` out, it's my math framework

# Gets some metadata about the project specifies
m.get_package("spurs-math")

# Gets version list
m.get_versions("spurs-math")

# Gets latest metadata
m.get_latest("spurs-math")

# Gets a particular version
m.get_release("spurs-math", "0.3.2.1")

# Deletes the build files
m.delete_local()

# Checks if the name exists
m.check_name("spurs-math")

# Gets downloads over the following time periods from pypistats.org
# day, week, month
m.get_downloads("spurs-math", "month")