import os

HOME = os.path.expanduser("~")


def find_file(name):

    print("\nSearching...")

    found = False

    for root, dirs, files in os.walk(HOME):

        if name in files:

            print(os.path.join(root, name))
            found = True

    if not found:

        print("File not found.")
