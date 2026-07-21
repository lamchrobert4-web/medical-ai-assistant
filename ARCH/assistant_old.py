from system import info, memory, top_memory, disk
from files import find_file
from apps import geany, firefox, terminal

print("=" * 40)
print(" Debian Personal Assistant")
print("=" * 40)
print("Type 'help' for commands.\n")

while True:

    cmd = input("assistant> ").strip().lower()

    if cmd == "help":

        print("""
Commands
--------
help
system
memory
disk
top
geany
firefox
terminal
find
exit
""")

    elif cmd == "system":
        info()

    elif cmd == "memory":
        memory()

    elif cmd == "disk":
        disk()

    elif cmd == "top":
        top_memory()

    elif cmd == "geany":
        geany()

    elif cmd == "firefox-esr":
        firefox()

    elif cmd == "terminal":
        terminal()

    elif cmd == "find":
        filename = input("Filename: ")
        find_file(filename)

    elif cmd == "exit":
        print("Goodbye!")
        break

    else:
        print("Unknown command. Type 'help'.")
