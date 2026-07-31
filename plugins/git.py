import os

COMMAND = "git"
DESCRIPTION = "Git tools"
VERSION = "2.0"


def run(args):

    while True:
        print("\nGit Tools")
        print("----------------")
        print("1 Status")
        print("2 Log")
        print("3 Branch")
        print("4 Diff")
        print("0 Back")

        choice = input("> ")

        if choice == "1":
            os.system("git status")

        elif choice == "2":
            os.system("git log --oneline -5")

        elif choice == "3":
            os.system("git branch")

        elif choice == "4":
            os.system("git diff")

        elif choice == "0":
            break

        else:
            print("Unknown option")
