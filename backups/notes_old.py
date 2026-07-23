import os

COMMAND = "notes"
DESCRIPTION = "Manage personal notes"
VERSION = "1.0"

NOTES_FILE = "data/notes.txt"


def run(args=None):

    print("Arguments:", args)
    print("Notes plugin")
    print("Use:")
    print(" notes add <text>")
    print(" notes")
    print(" notes clear")
