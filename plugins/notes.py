import os

COMMAND = "notes"
DESCRIPTION = "Manage personal notes"
VERSION = "1.0"

NOTES_FILE = "data/notes.txt"

def run(args=None):

    if not args:
        show_notes()
        return

    if args[0] == "add":
        if len(args) > 1:
            text = " ".join(args[1:])
            add_note(text)
        else:
            print("Please enter note text.")

    elif args[0] == "clear":
        clear_notes()


    else:
        print("Unknown notes command.")
        print("Use:")
        print(" notes add <text>")
        print(" notes")
        print(" notes clear")
        print(" notes search <text>")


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

def search_notes(text):

    if not os.path.exists(NOTES_FILE):
        print("No notes.")
        return

    with open(NOTES_FILE) as f:
        notes = f.readlines()

    found = False

    for i, note in enumerate(notes, 1):
        if text.lower() in note.lower():
            print(f"{i}. {note.strip()}")
            found = True

    if not found:
        print("No matching notes.")

def clear_notes():

    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)

    print("Notes cleared.")
