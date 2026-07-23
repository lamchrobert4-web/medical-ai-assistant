import os

COMMAND = "notes"
DESCRIPTION = "Manage personal notes"
VERSION = "1.0"

NOTES_FILE = "data/notes.txt"


def run(args=None):
    print("Notes plugin")
    print("Use:")
    print(" note add <text>")
    print(" notes")
    print(" note clear")


def add_note(text):

    os.makedirs("data", exist_ok=True)

    with open(NOTES_FILE, "a") as f:
        f.write(text + "\n")

    print("Note saved.")


def show_notes():

    if not os.path.exists(NOTES_FILE):
        print("No notes.")
        return

    with open(NOTES_FILE) as f:
        notes = f.readlines()

    for i, note in enumerate(notes, 1):
        print(f"{i}. {note.strip()}")


def clear_notes():

    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)

    print("Notes cleared.")
