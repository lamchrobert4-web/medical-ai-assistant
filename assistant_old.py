import os
import platform
import readline
import socket

from apps import firefox, geany, terminal
from files import find_file
from system import cpu, disk, info, ls, memory, pwd, top_memory, uptime

GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def banner():

    print("=" * 50)
    print(" Debian Personal Assistant v3.0")
    print("=" * 50)

    print("User      :", os.getenv("USER"))
    print("Host      :", socket.gethostname())
    print("Python    :", platform.python_version())
    print("Directory :", os.getcwd())

    print("=" * 50)


def cmd_find():
    filename = input("Filename: ")
    find_file(filename)


commands = {
    "system": info,
    "memory": memory,
    "disk": disk,
    "cpu": cpu,
    "uptime": uptime,
    "top": top_memory,
    "ls": ls,
    "pwd": pwd,
    "geany": geany,
    "firefox": firefox,
    "terminal": terminal,
    "find": cmd_find,
}

COMMANDS = list(commands.keys()) + ["help", "exit"]


def completer(text, state):
    matches = [c for c in COMMANDS if c.startswith(text)]
    if state < len(matches):
        return matches[state]
    return None


readline.set_completer(completer)
readline.parse_and_bind("tab: complete")

banner()

print("Type 'help' to see available commands.")

while True:

    # line = input("\nassistant> ").strip()
    # ~ line = input(f"{os.getcwd()} > ").strip()

    prompt = (
        GREEN
        + os.getenv("USER")
        + RESET
        + "@"
        + BLUE
        + socket.gethostname()
        + RESET
        + ":"
        + YELLOW
        + os.getcwd()
        + RESET
        + "$ "
    )

    line = input(prompt).strip()
    if not line:
        continue

    parts = line.split(maxsplit=1)
    cmd = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""

    if cmd == "exit":
        print(GREEN + "Goodbye!" + RESET)
        break

    elif cmd == "help":
        print("\nAvailable commands:\n")
        for c in sorted(commands):
            print(" ", c)
        print(" exit")

    elif cmd == "find":
        if arg:
            find_file(arg)
        else:
            filename = input("Filename: ")
            find_file(filename)

    elif cmd in commands:
        commands[cmd]()

    else:

        print(RED + "Unknown command. Type 'help'." + RESET)
