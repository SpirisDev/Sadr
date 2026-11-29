# This is the example of GitHub class, for handling Git operations
# without having to type all those commands manually :)

from sadr import GitHub

# Give the Git executable and the directory you're working in
g = GitHub("git", ".")

# First, check if Git is installed
print(g.check_git())

# Start a Git repository
g.git_init()

# Add all your files
g.git_add()

# Commit them
g.commit("Spiris")

# Connect your local repo to GitHub
g.remote("https://github.com/<USERNAME>/<REPO>.git")

# Push everything to GitHub
g.push()

# Pull the latest changes
g.pull()

# Get your recent commit history
print(g.log(10).decode())

# Create a new branch
g.create_branch("dev")

# Switch to it
g.switch("dev")

# And switch back to main
g.switch("main")

# Delete the branch if you don't need it anymore
g.delete_branch("dev")

# Clone a repository (you can also specify where to clone it)
g.clone("https://github.com/<USERNAME>/<REPO>.git", "./my-repo")