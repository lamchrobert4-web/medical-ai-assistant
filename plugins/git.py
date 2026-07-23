import os
COMMAND = "git"
DESCRIPTION = "Show Git repository status"
VERSION = "1.0"

def run(args=None):
    print("\nGit version:")
    os.system("git --version")

    print("\nRepository status:")
    os.system("git status")
