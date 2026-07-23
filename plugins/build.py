import os

COMMAND = "build"
DESCRIPTION = "Run project checks"
VERSION = "1.0"

def run(args=None):
    target = input("File to check (Enter for assistant.py): ").strip()

    if not target:
        target = "assistant.py"

    os.system(f"sh check.sh {target}")
